# Sudoku for Navigator

A Navigator plugin: Sudoku in a window off the ≡ menu, with fresh puzzles at three difficulties, pencil notes, hints,
checking, undo, the unfinished puzzle kept between sessions, and best times. Its user's manual is
[navigator_plugin_sudoku/docs/en/README.md](navigator_plugin_sudoku/docs/en/README.md), F1's page under *Plugins* once
it is installed.

It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install sudoku
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/sudoku                      # Navigator with it loaded from here
python -m navml build navigator_plugin_sudoku        # after changing a .nml (run in plugins/sudoku, PYTHONPATH=.:../..)
nav plugin check plugins/sudoku                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/sudoku/tests  # its tests
```

| Module | What it is |
|---|---|
| `puzzle.py` | The solver (backtracking on bitmasks), the singles a person uses, grading, and making a puzzle of a difficulty |
| `game.py` | One game: entries, notes, undo and redo, hints and their reasons, checking, its state as text |
| `sudoku_window/` | The window: making a puzzle on a thread, the clock, the end; `grid.py` paints the grid and takes the keys |
| `setup_dialog/` | *Setup*: the difficulty |
| `saved_game/`, `sudoku_score/` | The unfinished puzzle, and the best times (Navigator's `navigator.lib.utilities.scores.Board`) |
