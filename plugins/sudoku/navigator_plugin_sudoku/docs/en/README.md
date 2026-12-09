# Sudoku

Fill the grid so that every row, every column and every 3 × 3 box holds the digits 1 to 9 once each. Choose
`≡ > Games > Sudoku`. Each puzzle is made fresh and has exactly one solution.

## Playing

| Key | What it does |
|---|---|
| Arrows | Move the cursor (past an edge, round to the other side) |
| `1`–`9` | Enter the digit; the same digit again clears it |
| `Del`, `Backspace`, `0` | Clear the cell |
| `Ins`, `P` | Pencil mode on or off: digits then make notes |
| `Alt+1`–`Alt+9` | A note, in either mode |
| `F3` | A hint |
| `F6` | Check |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Undo / redo |
| `F2` | A new puzzle |
| `F4` | The best times |
| `F5` | Setup |
| `Esc` | Close the window |

A click picks a cell. The puzzle's own digits are bold and cannot be changed. A digit that clashes with another in
its row, column or box is shown in red, and every cell holding the digit at the cursor is marked.

**Notes**: small digits in a cell (up to three shown; the line under the grid lists all of the cursor cell's).
Entering a digit takes it out of the notes round it.

**Hint** fills one cell and says why: the only digit that fits it, or the only place left for a digit in its row,
column or box. **Check** marks the cells entered wrong, until your next move.

## Coming back to a puzzle

Close the window, or quit Navigator, with a puzzle unfinished, and it comes back as you left it (notes, time and
all) the next time you open Sudoku. `F2` starts a new one instead.

## Best times

The ten best times are kept for each difficulty. A puzzle solved with a hint is not ranked.

## Setup

| Difficulty | What solving it takes |
|---|---|
| Easy | Only cells where one digit alone fits; at least 36 digits given |
| Medium | Also digits with one place left in a row, column or box |
| Hard | More than that: pairs, chains, or trying a digit |

OK makes a new puzzle. It is kept in `navigator.ini` as `difficulty` under `[plugin_sudoku]`.
