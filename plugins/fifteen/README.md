# Fifteen puzzle for Navigator

A Navigator plugin: the sliding tile puzzle, 3 × 3 to 6 × 6, in a window off the ≡ menu, with the ten best games kept
per size. Its user's manual is [navigator_plugin_fifteen/docs/en/README.md](navigator_plugin_fifteen/docs/en/README.md),
F1's page under *Plugins* once it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install fifteen
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/fifteen                      # Navigator with it loaded from here
python -m navml build navigator_plugin_fifteen        # after changing a .nml (run in plugins/fifteen, PYTHONPATH=.:../..)
nav plugin check plugins/fifteen                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/fifteen/tests  # its tests
```

| Module | What it is |
|---|---|
| `puzzle.py` | The rules: always-solvable shuffles (the parity rule), slides, a click sliding a line, solved |
| `fifteen_window/` | The window, the clock, the end of a game; `tile_board.py` paints the tiles and takes the keys and clicks |
| `setup_dialog/` | *Setup*: the board's size |
| `fifteen_score/` | The best games' table, kept through Navigator's `navigator.lib.utilities.scores.Board` |
