# Packages for Navigator

A Navigator plugin for the system's packages: a *Package* column (the owner of each file), *Package of this file*, and
`pkg:///`, every installed package as a read-only directory of the files it installed. It reads dpkg's, pacman's or
rpm's database. Its user's manual is [navigator_plugin_packages/docs/en/README.md](navigator_plugin_packages/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install packages
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/packages                      # Navigator with it loaded from here
nav plugin check plugins/packages                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/packages/tests  # its tests, over package databases built under tmp
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the column and order, the annotator (with `needs=`), the `pkg` scheme, the right-click commands |
| `index.py` | The databases: dpkg's `.list` files and diversions, pacman's `files`/`desc`, rpm asked per directory; owners by real directory, each package's files |
| `panel.py` | The annotator, which notes each entry's real directory and reads the database on a thread of its own, never holding up the scan |
| `drive.py` | `pkg://`: packages as directories, their files read from the disk |

A first read of a large dpkg database takes a few seconds (about 2.8 s and 400 000 paths on a desktop with 3 300
packages): that is why the column looks the owner up when painted, and the panels are repainted once it is read.
