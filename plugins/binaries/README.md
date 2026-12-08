# Binaries for Navigator

A Navigator plugin that makes F3 on an ELF, PE or Mach-O file open a tree of what it is: its headers, segments and
sections, the libraries it needs and where they would be found on this machine, its symbols, imports and exports, and
its strings. Its user's manual is [navigator_plugin_binaries/docs/en/README.md](navigator_plugin_binaries/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It needs nothing beyond the standard library. It is **not** part of Navigator's own packages; users install it from
the plugin index:

```
nav plugin install binaries
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/binaries                      # Navigator with it loaded from here
python -m navml build navigator_plugin_binaries        # after changing a .nml (run in plugins/binaries, PYTHONPATH=.:../..)
nav plugin check plugins/binaries                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/binaries/tests  # its tests
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the F3 viewer (every name, told by the first bytes), *Binary information*, the settings page |
| `reader.py` | Reading at offsets with every read checked against the file's size |
| `elf.py`, `pe.py`, `macho.py` | Each format's headers and tables, into the tree's dictionaries |
| `ldcache.py`, `resolve.py` | Where each needed library would be found |
| `strings.py` | The printable runs, read in chunks |
| `tree.py` | Telling the kind and putting the tree together |
| `settings.py`, `settings_page/` | `[plugin_binaries]` and its page of Options > Settings |

The window is Navigator's own `StructWindow` over `structured.from_python(tree)`, whose branches are made when opened,
so a table of a hundred thousand symbols costs nothing until it is looked at.
