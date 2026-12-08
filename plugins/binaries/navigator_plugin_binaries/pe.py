"""PE (Windows ``.exe``/``.dll``/``.sys``, EFI): the COFF and optional
headers, the sections, the imported DLLs with their functions, and the
exports."""

from __future__ import annotations

import datetime
from typing import Any

from navkit.i18n import tr

from navigator_plugin_binaries.reader import MAX_ENTRIES, Reader, Truncated, counted, hexa

MACHINES = {0x14C: "x86", 0x8664: "x86-64", 0x1C0: "ARM", 0x1C4: "ARM Thumb-2", 0xAA64: "ARM64", 0x200: "IA-64",
            0x5064: "RISC-V 64", 0xEBC: "EFI byte code"}
SUBSYSTEMS = {1: "native", 2: "Windows GUI", 3: "Windows console", 9: "Windows CE", 10: "EFI application",
              11: "EFI boot service driver", 12: "EFI runtime driver", 14: "Xbox", 16: "Windows boot application"}
CHARACTERISTICS = {0x2: "executable", 0x20: "large address aware", 0x100: "32-bit", 0x1000: "system", 0x2000: "DLL"}
DLL_CHARACTERISTICS = {0x20: "high-entropy ASLR", 0x40: "ASLR", 0x100: "DEP", 0x400: "no SEH",
                       0x4000: "control flow guard", 0x8000: "terminal-server aware"}


def is_pe(reader: Reader) -> bool:
    try:
        if reader.read(0, 2) != b"MZ":
            return False
        (offset,) = reader.unpack("I", 0x3C)
        return reader.read(offset, 4) == b"PE\0\0"
    except Truncated:
        return False


def _flags(value: int, names: dict[int, str]) -> str:
    return ", ".join(name for bit, name in names.items() if value & bit) or hexa(value)


class Pe:
    def __init__(self, reader: Reader) -> None:
        self.reader = reader.with_order(True)
        self.problems: list[str] = []
        self.sections: list[tuple[str, int, int, int, int]] = []
        self.imports: list[str] = []
        (self.pe_at,) = self.reader.unpack("I", 0x3C)

    def header(self) -> dict[str, Any]:
        r = self.reader
        machine, count, stamp, _symbols_at, _symbols, optional_size, characteristics = r.unpack("HHIIIHH",
                                                                                                  self.pe_at + 4)
        self.section_count = count
        self.optional_at = self.pe_at + 24
        self.sections_at = self.optional_at + optional_size
        shown: dict[str, Any] = {
            tr("Machine"): MACHINES.get(machine, hexa(machine)),
            tr("Time stamp"): (datetime.datetime.fromtimestamp(stamp, datetime.UTC).strftime("%Y-%m-%d %H:%M:%S UTC")
                               if stamp else "0"),
            tr("Characteristics"): _flags(characteristics, CHARACTERISTICS),
        }
        self.directories: list[tuple[int, int]] = []
        self.wide = False
        if optional_size:
            (magic,) = r.unpack("H", self.optional_at)
            self.wide = magic == 0x20B
            shown[tr("Format")] = "PE32+" if self.wide else "PE32"
            (entry,) = r.unpack("I", self.optional_at + 16)
            base = r.unpack("Q", self.optional_at + 24)[0] if self.wide else r.unpack("I", self.optional_at + 28)[0]
            subsystem, dll = r.unpack("HH", self.optional_at + 68)
            at = self.optional_at + (108 if self.wide else 92)
            (directories,) = r.unpack("I", at)
            for index in range(min(directories, 16)):
                self.directories.append(r.unpack("II", at + 4 + index * 8))
            shown[tr("Entry point")] = hexa(entry)
            shown[tr("Image base")] = hexa(base)
            shown[tr("Subsystem")] = SUBSYSTEMS.get(subsystem, str(subsystem))
            shown[tr("DLL characteristics")] = _flags(dll, DLL_CHARACTERISTICS)
            if len(self.directories) > 14 and self.directories[14][0]:
                shown[tr("Runtime")] = ".NET"
        return shown

    def read_sections(self) -> list[dict[str, Any]]:
        r = self.reader
        shown = []
        for index in range(counted(self.section_count, 40, r.size - self.sections_at)):
            at = self.sections_at + index * 40
            name = r.read(at, 8).rstrip(b"\0").decode("utf-8", errors="replace")
            vsize, vaddr, raw_size, raw_at = r.unpack("IIII", at + 8)
            (flags,) = r.unpack("I", at + 36)
            self.sections.append((name, vaddr, max(vsize, raw_size), raw_at, raw_size))
            shown.append({tr("Name"): name, tr("Address"): hexa(vaddr), tr("Virtual size"): vsize,
                          tr("Offset"): hexa(raw_at), tr("Size"): raw_size, tr("Flags"): hexa(flags)})
        return shown

    def offset_of(self, rva: int) -> int:
        for _name, vaddr, size, raw_at, raw_size in self.sections:
            if vaddr <= rva < vaddr + size and rva - vaddr < raw_size:
                return raw_at + rva - vaddr
        raise Truncated(f"address {rva:#x} is in no section")

    def read_imports(self) -> dict[str, list[str]]:
        if len(self.directories) < 2 or not self.directories[1][0]:
            return {}
        r = self.reader
        at = self.offset_of(self.directories[1][0])
        shown: dict[str, list[str]] = {}
        entry = 8 if self.wide else 4
        ordinal_bit = 1 << (63 if self.wide else 31)
        for index in range(4096):
            lookup, _stamp, _chain, name_rva, thunks = r.unpack("IIIII", at + index * 20)
            if not (lookup or name_rva or thunks):
                break
            dll = r.cstring(self.offset_of(name_rva), 512)
            self.imports.append(dll)
            functions: list[str] = []
            try:
                table = self.offset_of(lookup or thunks)
                for each in range(MAX_ENTRIES):
                    (value,) = r.unpack("Q" if self.wide else "I", table + each * entry)
                    if not value:
                        break
                    if value & ordinal_bit:
                        functions.append(tr("ordinal {number}").format(number=value & 0xFFFF))
                    else:
                        functions.append(r.cstring(self.offset_of(value & 0x7FFFFFFF) + 2, 512))
            except Truncated as error:
                self.problems.append(f"{dll}: {error}")
            shown[dll] = functions
        return shown

    def read_exports(self) -> dict[str, Any]:
        if not self.directories or not self.directories[0][0]:
            return {}
        r = self.reader
        at = self.offset_of(self.directories[0][0])
        name_rva, base, functions, names, functions_rva, names_rva, ordinals_rva = r.unpack("IIIIIII", at + 12)
        shown: list[str] = []
        names_at, ordinals_at = self.offset_of(names_rva), self.offset_of(ordinals_rva)
        for index in range(counted(names, 4, r.size - names_at)):
            (rva,) = r.unpack("I", names_at + index * 4)
            (ordinal,) = r.unpack("H", ordinals_at + index * 2)
            shown.append(f"{r.cstring(self.offset_of(rva), 512)}  @{ordinal + base}")
        return {tr("Name"): r.cstring(self.offset_of(name_rva), 512) if name_rva else "",
                tr("Functions"): functions, tr("Exported names"): shown}


def read(reader: Reader) -> tuple[dict[str, Any], Pe]:
    pe = Pe(reader)
    tree: dict[str, Any] = {}

    def part(caption: str, make: Any) -> None:
        try:
            value = make()
        except (Truncated, IndexError, ValueError, OverflowError, OSError) as error:
            pe.problems.append(f"{caption}: {error}")
            return
        if value:
            tree[caption] = value

    part(tr("Header"), pe.header)
    part(tr("Sections"), pe.read_sections)
    part(tr("Imports"), pe.read_imports)
    part(tr("Exports"), pe.read_exports)
    return tree, pe
