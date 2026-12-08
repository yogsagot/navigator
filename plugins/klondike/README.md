# Klondike solitaire for Navigator

A Navigator plugin: Klondike patience in a window off the ≡ menu, drawing one or three, with mouse and keyboard,
undo, playing off the rest, and a record of deals. Its user's manual is
[navigator_plugin_klondike/docs/en/README.md](navigator_plugin_klondike/docs/en/README.md), F1's page under *Plugins*
once it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install klondike
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/klondike                      # Navigator with it loaded from here
python -m navml build navigator_plugin_klondike        # after changing a .nml (run in plugins/klondike, PYTHONPATH=.:../..)
nav plugin check plugins/klondike                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/klondike/tests  # its tests
```

| Module | What it is |
|---|---|
| `game.py` | The rules: the deal, runs and what accepts them, the stock, undo (whole snapshots), playing off the rest |
| `klondike_window/` | The window: the clock, the record; `table.py` paints the table and does picking up and putting down by keys and mouse |
| `setup_dialog/` | *Setup*: draw one or three |
| `klondike_record/` | Deals played and won, best time and fewest moves, per way of drawing |
