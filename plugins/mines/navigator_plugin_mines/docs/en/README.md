# Mines

The minefield game: some of the field's cells hide mines. Open every cell that is not a mine; a cell you open tells
how many mines touch it. Open a mine and the game is lost. Choose `≡ > Games > Mines`.

## Playing

Your first cell is never a mine, and opens an area to start from. A cell with no mines round it opens its neighbours
too. Mark a cell you are sure of with a flag; the counter over the field shows the mines left, less your flags.

| Mouse | What it does |
|---|---|
| Left button | Opens the cell. On an open number whose flags are all placed, opens every other cell round it |
| Right button | Flags a cell; again, a question mark (see Setup); again, nothing |
| Middle button | Opens round an open number, as the left button does on it |

| Key | What it does |
|---|---|
| Arrows, `Home`, `End`, `PgUp`, `PgDn` | Move the cursor |
| `Space`, `Enter` | Open the cell, or round an open number |
| `F`, `Ins` | Flag, question mark, nothing |
| `F2` | A new game |
| `F4` | The best times |
| `F5` | Setup |
| `Esc` | Close the window |

The clock starts with the first cell and stops while you are in another window.

## Best times

The ten best times are kept for each field. A time good enough for the list asks for your name.

## Setup

| Choice | What it does |
|---|---|
| Field | Beginner (9 × 9, 10 mines), Intermediate (16 × 16, 40 mines), Expert (30 × 16, 99 mines), or Custom |
| Width, Height, Mines | The custom field: 5 to 30 wide, 5 to 16 high, at least one mine and one free cell |
| Question marks | A flag's second right-click makes a question mark; off, it clears the flag |

OK starts a new game. They are kept in `navigator.ini` under `[plugin_mines]`.
