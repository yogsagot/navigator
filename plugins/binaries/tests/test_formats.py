"""Each format read into its tree, libraries resolved, strings found, and damaged files read in part."""

from __future__ import annotations

import io
import shutil
import sys
from pathlib import Path

import pytest
from conftest import fat_blob, macho_blob, pe_blob

from navigator_plugin_binaries import ldcache, strings
from navigator_plugin_binaries.reader import Reader
from navigator_plugin_binaries.tree import describe, kind_of, sniff

linux = pytest.mark.skipif(not sys.platform.startswith("linux"), reason="the machine's own binaries are ELF on Linux")


def reader(data: bytes) -> Reader:
    return Reader(io.BytesIO(data), len(data))


# -- ELF -------------------------------------------------------------------------------------------


@linux
def test_the_python_running_this_is_elf_and_needs_libc():
    kind, tree = describe(sys.executable, most=0)
    assert kind == "ELF"
    header = tree["Header"]
    assert header["Class"] in ("ELF64", "ELF32") and header["Machine"]
    assert "Interpreter" in header
    needed = tree.get("Needed libraries") or tree.get("All libraries loaded") or []
    if needed:  # a static python needs nothing
        assert all(" => " in line for line in needed)
    assert tree["Sections"] and tree["Program headers"]
    assert "Problems" not in tree


@linux
def test_true_resolves_libc_and_the_closure_includes_the_loader():
    kind, tree = describe(shutil.which("true") or "/bin/true", most=10)
    libc = [line for line in tree["Needed libraries"] if line.startswith("libc.so")]
    assert libc and "not found" not in libc[0]
    assert len(tree["Strings"]) <= 10


@linux
def test_a_truncated_elf_is_read_in_part_with_its_problems(tmp_path):
    whole = Path(shutil.which("true") or "/bin/true").read_bytes()
    cut = tmp_path / "cut"
    cut.write_bytes(whole[:200])
    kind, tree = describe(cut, most=0)
    assert kind == "ELF" and "Header" in tree
    assert tree["Problems"]


def test_garbage_is_not_a_binary(tmp_path):
    (tmp_path / "x").write_bytes(b"\x7fELF")
    with pytest.raises(ValueError):  # four bytes: not even the identification can be read
        describe(tmp_path / "x", most=0)
    (tmp_path / "y").write_bytes(b"hello world")
    assert sniff(tmp_path / "y") == ""
    with pytest.raises(ValueError):
        describe(tmp_path / "y")


# -- PE --------------------------------------------------------------------------------------------


def test_a_pe_dll_its_header_sections_imports_and_exports(tmp_path):
    path = tmp_path / "mine.dll"
    path.write_bytes(pe_blob())
    (tmp_path / "kernel32.DLL").write_bytes(b"MZ")
    assert sniff(path) == "pe"
    kind, tree = describe(path, most=0)
    assert kind == "PE"
    assert tree["Header"]["Machine"] == "x86-64" and tree["Header"]["Format"] == "PE32+"
    assert tree["Header"]["Subsystem"] == "Windows console"
    assert "ASLR" in tree["Header"]["DLL characteristics"]
    assert tree["Sections"][0]["Name"] == ".rdata"
    assert tree["Imports"] == {"KERNEL32.dll": ["ExitProcess"]}
    assert tree["Exports"]["Name"] == "mine.dll" and tree["Exports"]["Exported names"] == ["hello  @1"]
    # Found beside it, whatever its case.
    assert tree["Needed libraries"] == [f"KERNEL32.dll => {tmp_path / 'kernel32.DLL'}"]


def test_mz_without_a_pe_header_is_not_pe():
    assert kind_of(reader(b"MZ" + b"\0" * 100)) == ""


# -- Mach-O ----------------------------------------------------------------------------------------


def test_a_macho_its_commands_segments_symbols_and_rpath_library(tmp_path):
    (tmp_path / "bin").mkdir()
    (tmp_path / "lib").mkdir()
    (tmp_path / "lib" / "libfoo.dylib").write_bytes(b"")
    path = tmp_path / "bin" / "tool"
    path.write_bytes(macho_blob())
    kind, tree = describe(path, most=0)
    assert kind == "Mach-O"
    assert tree["Header"]["CPU"] == "x86-64" and tree["Header"]["Type"] == "executable"
    commands = [line["Command"] for line in tree["Load commands"]]
    assert commands == ["SEGMENT_64", "LOAD_DYLIB", "RPATH", "SYMTAB", "MAIN"]
    assert tree["Segments"][0]["Name"] == "__TEXT" and tree["Segments"][0]["Sections"][0].startswith("__text")
    assert tree["Run paths"] == ["@loader_path/../lib"]
    assert tree["Symbols"] == ["_main  GLOBAL 0x100003f00", "_printf  GLOBAL undefined"]
    assert tree["Needed libraries"] == [f"@rpath/libfoo.dylib => {tmp_path / 'bin' / '..' / 'lib' / 'libfoo.dylib'}"]


def test_a_universal_binary_is_each_slice(tmp_path):
    path = tmp_path / "fat"
    path.write_bytes(fat_blob(macho_blob()))
    kind, tree = describe(path, most=0)
    assert kind == "Mach-O"
    slice_ = tree["Architectures"]["x86-64"]
    assert slice_["Header"]["Type"] == "executable"
    assert slice_["Needed libraries"] == ["@rpath/libfoo.dylib => not found"]


def test_a_java_class_is_not_a_universal_binary():
    # The same magic, then a class file's version: 0.52 (Java 8).
    assert kind_of(reader(bytes.fromhex("cafebabe00000034") + b"\0" * 64)) == ""


# -- strings and the cache -------------------------------------------------------------------------


def test_strings_across_chunks_and_a_run_too_long_to_carry(monkeypatch):
    monkeypatch.setattr(strings, "CHUNK", 16)
    monkeypatch.setattr(strings, "CARRY_LIMIT", 40)
    data = b"\0\0hello world\0\0" + b"across-the-boundary" + b"\0" + b"x" * 100 + b"\0\0tail!!"
    found = strings.scan(io.BytesIO(data), len(data), shortest=6)
    texts = list(found.values())
    assert texts[0] == "hello world" and found["0x2"] == "hello world"
    assert "across-the-boundary" in texts
    assert any(text.startswith("xxxx") for text in texts)
    assert sum(text.startswith("x") for text in texts) == 1  # the long run once, its rest passed over
    assert texts[-1] == "tail!!"


def test_strings_stop_at_the_most_asked_for():
    data = b"\0".join([b"string%03d" % n for n in range(50)])
    assert len(strings.scan(io.BytesIO(data), len(data), most=7)) == 7


def test_the_ld_cache_format_is_read():
    import struct

    names = b"libfoo.so.1\0/opt/lib/libfoo.so.1\0"
    entries_at = len(ldcache.MAGIC) + 28
    strings_at = entries_at + 24
    data = (ldcache.MAGIC + struct.pack("<II4xI12x", 1, len(names), 0)
            + struct.pack("<iIIIQ", 0x0303, strings_at, strings_at + 12, 0, 0) + names)
    assert ldcache.entries(b"ld.so-1.7.0\0" + data) == {"libfoo.so.1": ["/opt/lib/libfoo.so.1"]}  # after the old format
    assert ldcache.entries(data) == {"libfoo.so.1": ["/opt/lib/libfoo.so.1"]}
