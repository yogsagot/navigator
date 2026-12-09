# Fifteen puzzle

The sliding tile puzzle: numbered tiles in a square with one gap, to be slid back into order, 1 in the top left and
the gap in the bottom right. Choose `≡ > Games > Fifteen puzzle`.

## Playing

- An arrow key slides the tile next to the gap into it: `Left` moves the tile on the gap's right to the left.
- A click on any tile in the gap's row or column slides it and the tiles between it and the gap, one place each.
- A tile already in its place is drawn in another colour.

The moves and the time are shown above the board. The clock starts with the first move and stops while you are in
another window. Every shuffle can be solved.

| Key | What it does |
|---|---|
| `F2` | A new game |
| `F4` | The best scores |
| `F5` | Setup |
| `Esc` | Close the window |

The same are in the window's *Game* menu and its right-click menu.

## Best scores

The ten best games for each board size are kept: the fewest moves first, the time beside them. A game good enough
for the list asks for your name.

## Setup

The board's size: 3 × 3 (eight tiles), 4 × 4 (the classic fifteen), 5 × 5 or 6 × 6. OK starts a new game on it. It is
kept in `navigator.ini` as `size` under `[plugin_fifteen]`.
