# Mines for Navigator

A Navigator plugin: the minefield game in a window off the ≡ menu, three fields and a custom one, mouse and keyboard,
the ten best times kept per field. Its user's manual is
[navigator_plugin_mines/docs/en/README.md](navigator_plugin_mines/docs/en/README.md), F1's page under *Plugins* once
it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install mines
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/mines                      # Navigator with it loaded from here
python -m navml build navigator_plugin_mines        # after changing a .nml (run in plugins/mines, PYTHONPATH=.:../..)
nav plugin check plugins/mines                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/mines/tests  # its tests
```

| Module | What it is |
|---|---|
| `game.py` | The rules: mines laid on the first reveal away from it, the flood, chording, marks, winning and losing |
| `mines_window/` | The window: the clock, the end of a game; `board.py` paints the field in the game's own colours and takes the keys and the mouse |
| `setup_dialog/` | *Setup*: the field, a custom one's size, question marks |
| `mines_score/` | The best times' table, kept through Navigator's `navigator.lib.utilities.scores.Board` |
