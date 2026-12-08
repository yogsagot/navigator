# Music for Navigator

A Navigator plugin for songs' tags: *Artist*, *Album*, *Title*, *Track* and *Length* columns and an order *by album and
track*; *Rename by tags* through Navigator's multi-rename box with `[F:artist]`, `[F:title]`... fields; and *Edit
tags* with Undo. Its user's manual is [navigator_plugin_music/docs/en/README.md](navigator_plugin_music/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It needs **mutagen**, which is GPL-2.0-or-later (the plugin itself is MIT). It is **not** part of Navigator's own
packages; users install it from the plugin index:

```
nav plugin install music
```

## Working on it

From Navigator's repository root, with its virtual environment (mutagen is in `requirements-dev.txt`):

```
nav --plugin-dev plugins/music                      # Navigator with it loaded from here
python -m navml build navigator_plugin_music        # after changing a .nml (run in plugins/music, PYTHONPATH=.:../..)
nav plugin check plugins/music                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/music/tests  # its tests, on tiny MP3s tagged with mutagen
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: columns, order, annotator (`needs=`), commands, the write job and `TagsUndo` |
| `audio.py` | Tags read (cached by path, size and time) and written, and the fields a rename uses |
| `panel.py` | The annotator, the columns' texts, the album order |
| `tags_dialog/` | The *Edit Tags* box: the fields the songs share, and only those changed answered |
