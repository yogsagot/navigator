# Directory sizes for Navigator

A Navigator plugin for Disk > *Directory sizes*: what takes the room under the active panel's directory, biggest
first, as `ncdu` shows it -- gone into and out of in memory, sorted by size, name or entries, the apparent size or
the room on the disk, an entry erased through the file manager's own F8. It was Navigator's own until 2026-12-10;
its menu item keeps its place on the Disk menu (`add_menu_item(in_place=True)`), and its commands their names. Its
user's manual is [navigator_plugin_dirsizes/docs/en/README.md](navigator_plugin_dirsizes/docs/en/README.md), in
every language Navigator's Help has, F1's page under *Plugins* once it is installed.

It needs nothing. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install dirsizes
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/dirsizes                      # Navigator with it loaded from here
nav plugin check plugins/dirsizes                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/dirsizes/tests  # its tests
```

After editing its `.nml`, in `plugins/dirsizes`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_dirsizes`. Its Help pictures: `./venv/bin/python tools/screenshot.py --only directory-sizes`
(with `--language CODE` for each translation), from `screenshots.py`.

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the command, the window's key table, the Disk menu item in its old place |
| `commands.py` | `OpenUsageWindow` and the window's sort, apparent-size and Go commands |
| `dirusage.py` | The model: one walk of the tree into memory on a thread, its rules (`ncdu -x`, hard links once) |
| `usage_window/` | The window (`.nml` and its handlers): reading, going in and out, sorting, F8, Go |
| `usage_list/` | The list: a row a directory entry, with its share as a bar |
| `styles/dirsizes.nss` | Dressed as Disk > Volumes is |
