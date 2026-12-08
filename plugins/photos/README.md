# Photos for Navigator

A Navigator plugin for pictures: *Taken*, *Camera* and *Pixels* columns and an order *by date taken*, *Rename by date
taken* through Navigator's multi-rename box, and *Transform pictures* (upright, smaller, without metadata, another
format). Its user's manual is [navigator_plugin_photos/docs/en/README.md](navigator_plugin_photos/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It needs Pillow. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install photos
```

## Working on it

From Navigator's repository root, with its virtual environment (Pillow is in `requirements-dev.txt`):

```
nav --plugin-dev plugins/photos                      # Navigator with it loaded from here
python -m navml build navigator_plugin_photos        # after changing a .nml (run in plugins/photos, PYTHONPATH=.:../..)
nav plugin check plugins/photos                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/photos/tests  # its tests
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: columns, order, the annotator (with `needs=`, so it runs only where they are shown), commands, menus |
| `exif.py` | Reading a picture's date taken, camera, size and orientation, with a cache |
| `panel.py` | The annotator and the columns' and order's functions |
| `transform.py` | The transform worker: each picture to a temporary file, then moved over its target |
| `transform_dialog/` | The *Transform Pictures* box |

Renaming goes through `Manager.multi_rename(panel, items=, rule=)`; transforming runs under `Manager.watch_job`, which
answers the worker's `file.write` question (`hooks.asker`).
