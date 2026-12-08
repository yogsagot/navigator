# Reversi for Navigator

A Navigator plugin: Reversi in a window off the ≡ menu, against the computer at three strengths or two people at one
keyboard, with undo and a record of games against the computer. Its user's manual is
[navigator_plugin_reversi/docs/en/README.md](navigator_plugin_reversi/docs/en/README.md), F1's page under *Plugins*
once it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install reversi
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/reversi                      # Navigator with it loaded from here
python -m navml build navigator_plugin_reversi        # after changing a .nml (run in plugins/reversi, PYTHONPATH=.:../..)
nav plugin check plugins/reversi                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/reversi/tests  # its tests
```

| Module | What it is |
|---|---|
| `game.py` | The rules: flips, moves, passing, the end, undo back to a side |
| `ai.py` | The computer: alpha-beta on positional weights (the squares beside a corner bad only while it is empty) and mobility; the strong player deepens within a second |
| `reversi_window/` | The window: whose turn, the computer thinking on a thread (a newer game or an undo drops its answer), the end; `board.py` paints the board |
| `setup_dialog/` | *Setup*: opponent, strength, your side |
| `reversi_record/` | Games won, lost and drawn against each strength |
