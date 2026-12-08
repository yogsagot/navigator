"""The binaries plugin's tests: run from Navigator's repository root (``pytest plugins/binaries/tests``)
or from ``plugins/binaries``.  PE and Mach-O files are built byte by byte; ELF is the machine's own."""

from __future__ import annotations

import struct
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_binaries"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


def pe_blob() -> bytes:
    """A PE32+ DLL: one section holding an import of KERNEL32.dll!ExitProcess and an export table naming `hello`."""
    section_rva, section_at, section_size = 0x1000, 0x200, 0x200
    data = bytearray(section_at + section_size)
    data[0:2] = b"MZ"
    struct.pack_into("<I", data, 0x3C, 0x80)
    data[0x80:0x84] = b"PE\0\0"
    optional_size = 240
    struct.pack_into("<HHIIIHH", data, 0x84, 0x8664, 1, 0, 0, 0, optional_size, 0x2022)
    optional = 0x98
    struct.pack_into("<H", data, optional, 0x20B)
    struct.pack_into("<I", data, optional + 16, 0x1100)          # entry point
    struct.pack_into("<Q", data, optional + 24, 0x180000000)     # image base
    struct.pack_into("<HH", data, optional + 68, 3, 0x160)       # console, ASLR + DEP + high entropy
    struct.pack_into("<I", data, optional + 108, 16)
    directories = optional + 112
    struct.pack_into("<II", data, directories + 0, section_rva + 0x100, 40)     # exports
    struct.pack_into("<II", data, directories + 8, section_rva, 40)             # imports
    sections = optional + optional_size
    data[sections:sections + 8] = b".rdata\0\0"
    struct.pack_into("<IIII", data, sections + 8, section_size, section_rva, section_size, section_at)

    def at(rva: int) -> int:
        return section_at + rva - section_rva

    # The import descriptor, then a zero one; the lookup table; the hint/name; the DLL's name.
    struct.pack_into("<IIIII", data, at(0x1000), 0x1040, 0, 0, 0x1060, 0x1040)
    struct.pack_into("<Q", data, at(0x1040), 0x1050)
    struct.pack_into("<H", data, at(0x1050), 0)
    data[at(0x1052):at(0x1052) + 12] = b"ExitProcess\0"
    data[at(0x1060):at(0x1060) + 13] = b"KERNEL32.dll\0"
    # The export directory: its name, one function, one name.
    struct.pack_into("<IIIIIII", data, at(0x1100) + 12, 0x1140, 1, 1, 1, 0x1150, 0x1154, 0x1158)
    struct.pack_into("<I", data, at(0x1150), 0x1100)
    struct.pack_into("<I", data, at(0x1154), 0x1160)
    struct.pack_into("<H", data, at(0x1158), 0)
    data[at(0x1140):at(0x1140) + 8] = b"mine.dll"
    data[at(0x1160):at(0x1160) + 6] = b"hello\0"
    return bytes(data)


def macho_blob() -> bytes:
    """A 64-bit little-endian Mach-O executable: a segment with a section, a library through @rpath, a run path and two symbols."""
    commands = bytearray()
    # LC_SEGMENT_64 __TEXT with one section __text.
    segment = struct.pack("<II16sQQQQiiII", 0x19, 72 + 80, b"__TEXT", 0x100000000, 0x4000, 0, 0x4000, 5, 5, 1, 0)
    section = struct.pack("<16s16sQQIIIIIIII", b"__text", b"__TEXT", 0x100003F00, 0x20, 0x3F00, 4, 0, 0, 0, 0, 0, 0)
    commands += segment + section
    name = b"@rpath/libfoo.dylib\0"
    size = (24 + len(name) + 7) // 8 * 8
    commands += struct.pack("<IIIIII", 0xC, size, 24, 0, 0, 0) + name.ljust(size - 24, b"\0")
    rpath = b"@loader_path/../lib\0"
    size = (12 + len(rpath) + 7) // 8 * 8
    commands += struct.pack("<III", 0x8000001C, size, 12) + rpath.ljust(size - 12, b"\0")
    symtab_at = len(commands)
    commands += struct.pack("<IIIIII", 0x2, 24, 0, 0, 0, 0)  # filled in below
    commands += struct.pack("<IIQQ", 0x80000028, 24, 0x3F00, 0)
    header = struct.pack("<IiiIIII4x", 0xFEEDFACF, 0x01000007, 3, 2, 5, len(commands), 0)
    body = bytearray(header + commands)
    strings = b"\0_main\0_printf\0"
    symbols = struct.pack("<IBBHQ", 1, 0x0F, 1, 0, 0x100003F00) + struct.pack("<IBBHQ", 7, 0x01, 0, 0, 0)
    symoff = len(body)
    stroff = symoff + len(symbols)
    struct.pack_into("<IIII", body, len(header) + symtab_at + 8, symoff, 2, stroff, len(strings))
    return bytes(body + symbols + strings)


def fat_blob(thin: bytes) -> bytes:
    """A universal binary holding *thin* as its one x86-64 slice."""
    offset = 0x1000
    head = struct.pack(">IIiiIII", 0xCAFEBABE, 1, 0x01000007, 3, offset, len(thin), 12)
    return head.ljust(offset, b"\0") + thin
