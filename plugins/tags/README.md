# Tags for Navigator

A Navigator plugin for file tags as KDE's Dolphin and Baloo keep them (the `user.xdg.tags` extended attribute): a
mark after a tagged name, a *Tags* column, an order *by tags*, *Tag...* for the selection and *Find by tag...*. Its
user's manual is [navigator_plugin_tags/docs/en/README.md](navigator_plugin_tags/docs/en/README.md), F1's page
under *Plugins* once it is installed.

It needs nothing installed. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install tags
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/tags                      # Navigator with it loaded from here
nav plugin check plugins/tags                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/tags/tests  # its tests (skipped where the temporary directory keeps no user attributes)
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: commands, Utilities > Plugins > Tags, the right-click entry, the panel's annotator, column, order and mark |
| `xdgtags.py` | The attribute's format: reading, writing, parsing what was typed |
| `panel.py` | The annotator (on the panel's reading thread), the column's text, the order's key, the mark |
| `actions.py` | *Tag...* and *Find by tag...*; writing through `Manager.apply_attributes`; `TagsUndo` |
| `styles/tags.nss` | The mark's colour, from the theme's git colours |

Tags are written through `Manager.apply_attributes`, so the `file.attributes` hook, *As root* and the progress box
are Alt+E's; the found files are shown with `Manager.show_listing`.
