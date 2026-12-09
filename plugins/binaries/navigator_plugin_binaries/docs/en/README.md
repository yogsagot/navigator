# Binaries

The binaries plugin shows what an executable or a library is. `F3` on one opens it as a tree, the way `F3` shows a
JSON file's data: open a branch with `Enter` or `Right`, search with `F7`, copy a value with `Ctrl+Shift+C`.
`Shift+F3` turns to the file's bytes, and `Alt+F3` shows the bytes to begin with.

A file is recognised by its first bytes, not its name, so a program with no extension opens too:

| Kind | Where it comes from |
|---|---|
| ELF | Linux, the BSDs and most other Unix systems: programs, `.so` libraries, `.o` objects, kernel modules |
| PE | Windows and EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS and iOS, including universal files holding several architectures |

## What the tree holds

- **File**: the path, the size and the kind.
- **Header**: 32- or 64-bit, the byte order, the processor, the type (program, library, object), the entry point.
  For ELF, the program interpreter (the dynamic linker).
- **Program headers**, **Sections** (ELF, PE), **Load commands** and **Segments** (Mach-O): where each part is in the
  file and in memory.
- **Dynamic** (ELF): the libraries it needs, its own soname and its run paths.
- **Needed libraries**: each library it loads, and where it would be found on this computer, or *not found*. For ELF
  this is what the dynamic linker would do: the run paths, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` and the default
  directories, taking only a library of the same processor and size. **All libraries loaded** follows the libraries'
  own needs too, as `ldd` does, without running anything. For a Windows file only its own directory is looked in.
- **Symbols**, **Dynamic symbols** (ELF, Mach-O), **Imports** and **Exports** (PE): each name, its kind and its
  address, or *undefined* when another library provides it.
- **Strings**: the runs of readable text in the file, as `strings` finds them, each under its offset.
- **Problems**: what could not be read, when the file is damaged or cut short. What could be read is still shown.

A large file is read under a *Reading file* box, which `Esc` cancels. Only files on the disk are read this way; on
another drive `F3` shows the bytes.

A panel's right-click menu (under *Plugins*) has *Binary information* on an executable file or a library, which opens the tree even
when `F3` is set to show the bytes.

## Settings

`Options > Settings > Binaries`:

| Setting | What it does |
|---|---|
| *F3 opens an executable's information* | Off, `F3` shows a binary's bytes as it does any file's; the right-click menu (under *Plugins*) still opens the tree |
| *Shortest string* | The fewest characters in a row counted as a string (6 at first) |
| *Most strings listed* | The most strings the tree holds (50000 at first); 0 lists none and reads faster |
