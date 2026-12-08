"""ELF (Linux, the BSDs, most Unixes): the header, program headers,
sections, the dynamic section and both symbol tables.  Works without section
headers too (a stripped file): the dynamic section is then found through
``PT_DYNAMIC`` and its strings through the load segments."""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator_plugin_binaries.reader import Reader, Truncated, counted, hexa

MAGIC = b"\x7fELF"

TYPES = {0: "NONE", 1: "REL (relocatable)", 2: "EXEC (executable)", 3: "DYN (shared object or PIE)", 4: "CORE"}
MACHINES = {
    0: "none", 2: "SPARC", 3: "x86", 8: "MIPS", 20: "PowerPC", 21: "PowerPC64", 22: "S/390", 40: "ARM",
    42: "SuperH", 43: "SPARC V9", 50: "IA-64", 62: "x86-64", 183: "AArch64", 243: "RISC-V", 247: "BPF",
    258: "LoongArch",
}
OSABI = {0: "System V", 3: "Linux", 6: "Solaris", 9: "FreeBSD", 12: "OpenBSD", 2: "NetBSD"}
SEGMENTS = {0: "NULL", 1: "LOAD", 2: "DYNAMIC", 3: "INTERP", 4: "NOTE", 5: "SHLIB", 6: "PHDR", 7: "TLS",
            0x6474E550: "GNU_EH_FRAME", 0x6474E551: "GNU_STACK", 0x6474E552: "GNU_RELRO", 0x6474E553: "GNU_PROPERTY"}
SECTION_TYPES = {0: "NULL", 1: "PROGBITS", 2: "SYMTAB", 3: "STRTAB", 4: "RELA", 5: "HASH", 6: "DYNAMIC", 7: "NOTE",
                 8: "NOBITS", 9: "REL", 11: "DYNSYM", 14: "INIT_ARRAY", 15: "FINI_ARRAY", 0x6FFFFFF6: "GNU_HASH",
                 0x6FFFFFFE: "VERNEED", 0x6FFFFFFF: "VERSYM", 0x6FFFFFFD: "VERDEF"}
SYMBOL_TYPES = {0: "NOTYPE", 1: "OBJECT", 2: "FUNC", 3: "SECTION", 4: "FILE", 5: "COMMON", 6: "TLS", 10: "IFUNC"}
BINDS = {0: "LOCAL", 1: "GLOBAL", 2: "WEAK", 10: "UNIQUE"}
DYNAMIC_TAGS = {1: "NEEDED", 14: "SONAME", 15: "RPATH", 29: "RUNPATH", 12: "INIT", 13: "FINI", 30: "FLAGS",
                0x6FFFFFFB: "FLAGS_1", 5: "STRTAB", 6: "SYMTAB", 10: "STRSZ"}
_STRING_TAGS = {1, 14, 15, 29}


class Elf:
    """One ELF file read: :attr:`tree` what the window shows, and the facts
    library resolution needs."""

    def __init__(self, reader: Reader) -> None:
        self.problems: list[str] = []
        ident = reader.read(0, 16)
        if ident[:4] != MAGIC:
            raise Truncated("not an ELF file")
        self.wide = ident[4] == 2
        self.reader = reader.with_order(ident[5] != 2)
        self.ident = ident
        self.needed: list[str] = []
        self.rpath: list[str] = []
        self.runpath: list[str] = []
        self.interpreter = ""
        self.machine = 0
        self.loads: list[tuple[int, int, int]] = []

    # -- reading ----------------------------------------------------------------------------

    def header(self) -> dict[str, Any]:
        r = self.reader
        if self.wide:
            (kind, machine, _version, entry, phoff, shoff, flags, _ehsize, phentsize, phnum, shentsize, shnum,
             shstrndx) = r.unpack("HHIQQQIHHHHHH", 16)
        else:
            (kind, machine, _version, entry, phoff, shoff, flags, _ehsize, phentsize, phnum, shentsize, shnum,
             shstrndx) = r.unpack("HHIIIIIHHHHHH", 16)
        self.machine = machine
        self.ph = (phoff, phentsize, phnum)
        self.sh = (shoff, shentsize, shnum, shstrndx)
        return {
            tr("Class"): "ELF64" if self.wide else "ELF32",
            tr("Byte order"): tr("little-endian") if r.order == "<" else tr("big-endian"),
            tr("OS/ABI"): OSABI.get(self.ident[7], str(self.ident[7])),
            tr("Type"): TYPES.get(kind, hexa(kind)),
            tr("Machine"): MACHINES.get(machine, str(machine)),
            tr("Entry point"): hexa(entry),
            tr("Flags"): hexa(flags),
        }

    def program_headers(self) -> list[dict[str, Any]]:
        phoff, size, count = self.ph
        r = self.reader
        shown = []
        for index in range(counted(count, size, r.size - phoff)):
            at = phoff + index * size
            if self.wide:
                kind, flags, offset, vaddr, _paddr, filesz, memsz, align = r.unpack("IIQQQQQQ", at)
            else:
                kind, offset, vaddr, _paddr, filesz, memsz, flags, align = r.unpack("IIIIIIII", at)
            name = SEGMENTS.get(kind, hexa(kind))
            if kind == 1:
                self.loads.append((vaddr, offset, filesz))
            elif kind == 3:
                try:
                    self.interpreter = r.cstring(offset, min(filesz, 4096))
                except Truncated as error:
                    self.problems.append(str(error))
            elif kind == 2:
                self.dynamic_segment = (offset, filesz)
            shown.append({tr("Type"): name, tr("Offset"): hexa(offset), tr("Address"): hexa(vaddr),
                          tr("File size"): filesz, tr("Memory size"): memsz,
                          tr("Flags"): "".join(c if flags & bit else "-" for c, bit in (("R", 4), ("W", 2), ("X", 1))),
                          tr("Alignment"): hexa(align)})
        return shown

    def section_headers(self) -> list[tuple[str, int, int, int, int, int, int, int]]:
        """Each section: name, type, flags, address, offset, size, link, entry size."""
        shoff, size, count, strndx = self.sh
        r = self.reader
        raw = []
        for index in range(counted(count, size, r.size - shoff) if shoff else 0):
            at = shoff + index * size
            if self.wide:
                name, kind, flags, addr, offset, length, link, _info, _align, entsize = r.unpack("IIQQQQIIQQ", at)
            else:
                name, kind, flags, addr, offset, length, link, _info, _align, entsize = r.unpack("IIIIIIIIII", at)
            raw.append((name, kind, flags, addr, offset, length, link, entsize))
        names_at = raw[strndx][4] if 0 <= strndx < len(raw) else None
        sections = []
        for name, *rest in raw:
            try:
                text = r.cstring(names_at + name, 256) if names_at is not None else ""
            except Truncated:
                text = "?"
            sections.append((text, *rest))
        self.sections = sections
        return sections

    def offset_of(self, address: int) -> int | None:
        """Where the virtual *address* is in the file, by the load segments."""
        for vaddr, offset, filesz in self.loads:
            if vaddr <= address < vaddr + filesz:
                return offset + address - vaddr
        return None

    def dynamic(self) -> dict[str, Any]:
        r = self.reader
        found = next(((offset, size, link) for _n, kind, _f, _a, offset, size, link, _e in getattr(self, "sections", ())
                      if kind == 6), None)
        strings_at: int | None = None
        if found is not None:
            offset, size, link = found
            if 0 <= link < len(self.sections):
                strings_at = self.sections[link][4]
        elif hasattr(self, "dynamic_segment"):
            offset, size = self.dynamic_segment
        else:
            return {}
        entry = 16 if self.wide else 8
        entries = []
        for index in range(counted(size // entry, entry, r.size - offset)):
            tag, value = r.unpack("qQ" if self.wide else "iI", offset + index * entry)
            if tag == 0:
                break
            entries.append((tag, value))
            if tag == 5 and strings_at is None:
                strings_at = self.offset_of(value)
        shown: dict[str, Any] = {}
        for tag, value in entries:
            name = DYNAMIC_TAGS.get(tag)
            if name is None:
                continue
            if tag in _STRING_TAGS:
                try:
                    text = r.cstring(strings_at + value) if strings_at is not None else hexa(value)
                except Truncated as error:
                    self.problems.append(str(error))
                    continue
                if tag == 1:
                    self.needed.append(text)
                elif tag == 15:
                    self.rpath.extend(part for part in text.split(":") if part)
                elif tag == 29:
                    self.runpath.extend(part for part in text.split(":") if part)
                shown.setdefault(name, []).append(text)
            else:
                shown[name] = hexa(value)
        return {key: (value[0] if isinstance(value, list) and len(value) == 1 and key != "NEEDED" else value)
                for key, value in shown.items()}

    def symbols(self, kind: int) -> list[str]:
        """The symbol table of section type *kind* (``SYMTAB`` 2, ``DYNSYM`` 11), a line a symbol."""
        r = self.reader
        found = []
        for _name, section_kind, _f, _a, offset, size, link, entsize in getattr(self, "sections", ()):
            if section_kind != kind or not 0 <= link < len(self.sections):
                continue
            strings_at = self.sections[link][4]
            entsize = entsize or (24 if self.wide else 16)
            for index in range(1, counted(size // entsize, entsize, r.size - offset)):
                at = offset + index * entsize
                if self.wide:
                    name, info, _other, shndx, value, length = r.unpack("IBBHQQ", at)
                else:
                    name, value, length, info, _other, shndx = r.unpack("IIIBBH", at)
                try:
                    text = r.cstring(strings_at + name, 1024) if name else ""
                except Truncated:
                    text = "?"
                if not text:
                    continue
                kind_name = SYMBOL_TYPES.get(info & 0xF, str(info & 0xF))
                bind = BINDS.get(info >> 4, str(info >> 4))
                where = tr("undefined") if shndx == 0 else hexa(value)
                found.append(f"{text}  {kind_name} {bind} {where} ({length})")
        return found


def read(reader: Reader) -> tuple[dict[str, Any], Elf]:
    """The tree of an ELF file, and the file read (for its libraries)."""
    elf = Elf(reader)
    tree: dict[str, Any] = {}

    def part(caption: str, make: Any) -> None:
        try:
            value = make()
        except (Truncated, IndexError, ValueError) as error:
            elf.problems.append(f"{caption}: {error}")
            return
        if value:
            tree[caption] = value

    part(tr("Header"), elf.header)
    part(tr("Program headers"), elf.program_headers)
    if elf.interpreter:
        tree[tr("Header")][tr("Interpreter")] = elf.interpreter

    def sections() -> list[dict[str, Any]]:
        return [{tr("Name"): name, tr("Type"): SECTION_TYPES.get(kind, hexa(kind)), tr("Address"): hexa(addr),
                 tr("Offset"): hexa(offset), tr("Size"): size}
                for name, kind, _flags, addr, offset, size, _link, _entsize in elf.section_headers()]

    part(tr("Sections"), sections)
    part(tr("Dynamic"), elf.dynamic)
    part(tr("Dynamic symbols"), lambda: elf.symbols(11))
    part(tr("Symbols"), lambda: elf.symbols(2))
    return tree, elf
