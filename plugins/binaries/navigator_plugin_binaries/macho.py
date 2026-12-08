"""Mach-O (macOS, iOS): the header, load commands, segments and sections,
the libraries it loads with its run-path list, and its symbols.  A universal
("fat") file is each architecture's slice in turn."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator_plugin_binaries.reader import MAX_ENTRIES, Reader, Truncated, counted, hexa

#: The four thin magics as the file's first four bytes read big-endian: (64-bit, little-endian).
THIN = {0xFEEDFACE: (False, False), 0xFEEDFACF: (True, False), 0xCEFAEDFE: (False, True), 0xCFFAEDFE: (True, True)}
FAT = {0xCAFEBABE: False, 0xCAFEBABF: True}

CPUS = {7: "x86", 0x01000007: "x86-64", 12: "ARM", 0x0100000C: "ARM64", 0x0200000C: "ARM64_32", 18: "PowerPC",
        0x01000012: "PowerPC64"}
FILE_TYPES = {1: "object", 2: "executable", 3: "fixed VM library", 4: "core", 5: "preloaded", 6: "dynamic library",
              7: "dynamic linker", 8: "bundle", 9: "library stub", 10: "debug symbols", 11: "kext bundle"}
COMMANDS = {0x1: "SEGMENT", 0x19: "SEGMENT_64", 0x2: "SYMTAB", 0xB: "DYSYMTAB", 0xC: "LOAD_DYLIB", 0xD: "ID_DYLIB",
            0xE: "LOAD_DYLINKER", 0x1B: "UUID", 0x80000018: "LOAD_WEAK_DYLIB", 0x8000001C: "RPATH",
            0x8000001F: "REEXPORT_DYLIB", 0x20: "LAZY_LOAD_DYLIB", 0x80000028: "MAIN", 0x32: "BUILD_VERSION",
            0x24: "VERSION_MIN_MACOSX", 0x25: "VERSION_MIN_IPHONEOS", 0x1D: "CODE_SIGNATURE",
            0x80000022: "DYLD_INFO_ONLY", 0x26: "FUNCTION_STARTS", 0x29: "DATA_IN_CODE", 0x2A: "SOURCE_VERSION",
            0x80000033: "DYLD_EXPORTS_TRIE", 0x80000034: "DYLD_CHAINED_FIXUPS"}
_DYLIBS = {0xC, 0x80000018, 0x8000001F, 0x20}
PLATFORMS = {1: "macOS", 2: "iOS", 3: "tvOS", 4: "watchOS", 6: "Mac Catalyst", 11: "visionOS"}


def magic_of(head: bytes) -> int:
    return int.from_bytes(head[:4], "big") if len(head) >= 4 else 0


def is_fat(reader: Reader) -> bool:
    """A universal binary, not a Java class (same magic; a class's version is where the count would be)."""
    try:
        magic, count = reader.with_order(False).unpack("II", 0)
    except Truncated:
        return False
    return magic in FAT and 0 < count < 20


class MachO:
    def __init__(self, reader: Reader) -> None:
        magic = magic_of(reader.read(0, 4))
        if magic not in THIN:
            raise Truncated("not a Mach-O file")
        self.wide, little = THIN[magic]
        self.reader = reader.with_order(little)
        self.problems: list[str] = []
        self.libraries: list[str] = []
        self.rpaths: list[str] = []
        self.symtab: tuple[int, int, int, int] | None = None

    def header(self) -> dict[str, Any]:
        cpu, _sub, kind, self.ncmds, self.sizeofcmds, flags = self.reader.unpack("iiIIII", 4)
        self.commands_at = 32 if self.wide else 28
        return {tr("Class"): "64-bit" if self.wide else "32-bit", tr("CPU"): CPUS.get(cpu, hexa(cpu & 0xFFFFFFFF)),
                tr("Type"): FILE_TYPES.get(kind, str(kind)), tr("Flags"): hexa(flags)}

    def commands(self) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        r = self.reader
        shown: list[dict[str, Any]] = []
        segments: list[dict[str, Any]] = []
        at = self.commands_at
        end = min(at + self.sizeofcmds, r.size)
        for _index in range(min(self.ncmds, 4096)):
            if at + 8 > end:
                break
            command, size = r.unpack("II", at)
            if size < 8:
                raise Truncated(f"a load command at {at:#x} says it is {size} bytes")
            name = COMMANDS.get(command, hexa(command))
            line: dict[str, Any] = {tr("Command"): name}
            if command in _DYLIBS or command == 0xD:
                (offset,) = r.unpack("I", at + 8)
                path = r.cstring(at + offset, size)
                line[tr("Path")] = path
                if command in _DYLIBS:
                    self.libraries.append(path)
            elif command in (0xE, 0x8000001C):
                (offset,) = r.unpack("I", at + 8)
                path = r.cstring(at + offset, size)
                line[tr("Path")] = path
                if command == 0x8000001C:
                    self.rpaths.append(path)
            elif command == 0x1B:
                line[tr("UUID")] = r.read(at + 8, 16).hex()
            elif command == 0x80000028:
                line[tr("Entry point")] = hexa(r.unpack("Q", at + 8)[0])
            elif command == 0x32:
                platform, minos, sdk = r.unpack("III", at + 8)
                line[tr("Platform")] = PLATFORMS.get(platform, str(platform))
                line[tr("Minimum OS")] = f"{minos >> 16}.{(minos >> 8) & 0xFF}.{minos & 0xFF}"
            elif command == 0x2:
                self.symtab = r.unpack("IIII", at + 8)
            elif command in (0x1, 0x19):
                segments.append(self._segment(at, command == 0x19))
            shown.append(line)
            at += size
        return shown, segments

    def _segment(self, at: int, wide: bool) -> dict[str, Any]:
        r = self.reader
        name = r.read(at + 8, 16).rstrip(b"\0").decode("utf-8", errors="replace")
        if wide:
            vmaddr, vmsize, fileoff, filesize, _maxprot, _initprot, nsects, _flags = r.unpack("QQQQiiII", at + 24)
            first, size = at + 72, 80
        else:
            vmaddr, vmsize, fileoff, filesize, _maxprot, _initprot, nsects, _flags = r.unpack("IIIIiiII", at + 24)
            first, size = at + 56, 68
        sections = []
        for index in range(min(nsects, 256)):
            each = first + index * size
            section = r.read(each, 16).rstrip(b"\0").decode("utf-8", errors="replace")
            addr, length = r.unpack("QQ" if wide else "II", each + 32)
            sections.append(f"{section}  {hexa(addr)} ({length})")
        return {tr("Name"): name, tr("Address"): hexa(vmaddr), tr("Memory size"): vmsize,
                tr("Offset"): hexa(fileoff), tr("File size"): filesize, tr("Sections"): sections}

    def symbols(self) -> list[str]:
        if self.symtab is None:
            return []
        r = self.reader
        symoff, nsyms, stroff, strsize = self.symtab
        size = 16 if self.wide else 12
        shown = []
        for index in range(counted(nsyms, size, r.size - symoff)):
            strx, kind, sect, _desc, value = r.unpack("IBBHQ" if self.wide else "IBBHI", symoff + index * size)
            if kind & 0xE0:
                continue  # a debugging entry
            if not strx or strx >= strsize:
                continue
            name = r.cstring(stroff + strx, 1024)
            where = tr("undefined") if (kind & 0x0E) == 0 else hexa(value)
            scope = "GLOBAL" if kind & 0x01 else "LOCAL"
            shown.append(f"{name}  {scope} {where}")
            if len(shown) >= MAX_ENTRIES:
                break
        return shown


def read_thin(reader: Reader) -> tuple[dict[str, Any], MachO]:
    macho = MachO(reader)
    tree: dict[str, Any] = {}

    def part(caption: str, make: Any) -> Any:
        try:
            value = make()
        except (Truncated, IndexError, ValueError) as error:
            macho.problems.append(f"{caption}: {error}")
            return None
        return value

    header = part(tr("Header"), macho.header)
    if header:
        tree[tr("Header")] = header
        found = part(tr("Load commands"), macho.commands)
        if found:
            commands, segments = found
            tree[tr("Load commands")] = commands
            if segments:
                tree[tr("Segments")] = segments
            if macho.rpaths:
                tree[tr("Run paths")] = macho.rpaths
        symbols = part(tr("Symbols"), macho.symbols)
        if symbols:
            tree[tr("Symbols")] = symbols
    return tree, macho


def read_fat(reader: Reader) -> list[tuple[str, dict[str, Any], MachO | None, list[str]]]:
    """Each slice of a universal file: its architecture's name, its tree, the file read and its problems."""
    big = reader.with_order(False)
    magic, count = big.unpack("II", 0)
    wide = FAT[magic]
    size = 32 if wide else 20
    slices = []
    for index in range(min(count, 20)):
        at = 8 + index * size
        if wide:
            cpu, _sub, offset, length, _align, _reserved = big.unpack("iiQQII", at)
        else:
            cpu, _sub, offset, length, _align = big.unpack("iiIII", at)
        name = CPUS.get(cpu, hexa(cpu & 0xFFFFFFFF))
        try:
            tree, macho = read_thin(reader.slice(offset, length))
            slices.append((name, tree, macho, macho.problems))
        except Truncated as error:
            slices.append((name, {}, None, [str(error)]))
    return slices
