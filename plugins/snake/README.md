# Snake for Navigator

A Navigator plugin: Snake in a window off the ≡ menu, nine speeds, walls or wrap-around, the ten best games kept. Its
user's manual is [navigator_plugin_snake/docs/en/README.md](navigator_plugin_snake/docs/en/README.md), F1's page under
*Plugins* once it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install snake
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/snake                      # Navigator with it loaded from here
python -m navml build navigator_plugin_snake        # after changing a .nml (run in plugins/snake, PYTHONPATH=.:../..)
nav plugin check plugins/snake                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/snake/tests  # its tests
```

| Module | What it is |
|---|---|
| `game.py` | The rules: steps by the speed's delay (the caller's time), two turns kept ahead, food, walls or wrapping, the end |
| `snake_window/` | The window: the clock (real time between ticks), pausing when the keyboard goes elsewhere, the end; `field.py` paints the field in the game's own colours and takes the arrows |
| `setup_dialog/` | *Setup*: the speed and the walls |
| `snake_score/` | The best games' table, kept through Navigator's `navigator.lib.utilities.scores.Board` |
