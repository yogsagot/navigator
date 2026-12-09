# Klondike solitaire

The patience game for one player. Choose `≡ > Games > Klondike solitaire`.

## The rules

The deck is dealt into seven columns, the last card of each face up; the rest is the stock, top left. Move all 52
cards up to the four foundations, top right: each starts with an Ace and builds up in one suit to the King.

- In the columns, a card goes on one a rank higher of the other colour (a red 7 on a black 8). A run built that way
  moves together.
- An empty column takes only a King (with whatever is built on it).
- When a column's face-up cards are moved away, the card under them turns up.
- The stock deals to the waste beside it, one card at a time or three (see Setup); only the waste's top card can be
  played. When the stock is empty, it takes the waste back and deals again.

## Playing

With the mouse: click a card to pick it up, together with the cards on it; click a pile to put them there. Clicking
the stock draws. A double click sends a card to its foundation.

| Key | What it does |
|---|---|
| `Left`, `Right` | Move the cursor from pile to pile |
| `1`–`7` | Go to that column |
| `Up`, `Down` | In a column, the card to pick up (and with it those below it) |
| `Enter` | Pick up, or put down on the cursor's pile |
| `Esc` | Put back what you picked up (with nothing picked up: close the window) |
| `Space` | Draw from the stock |
| `F`, `Ins` | Send the cursor's card to its foundation |
| `Ctrl+Z`, `Alt+Backspace` | Undo |
| `F3` | Play off the rest: once every card is face up, everything left goes up by itself |
| `F2` | A new deal |
| `F4` | The record |
| `F5` | Setup |

What you picked up is shown in yellow. A column's face-down cards are folded into one card with their number on it.
The moves and the time are shown over the table; the clock starts with your first move and stops while you are in
another window.

## Record

For each way of drawing: the deals played and won, the fastest win and the win in the fewest moves. A deal counts
as played once you have made a move in it.

## Setup

Draw one card at a time, or three (harder). OK deals again. It is kept in `navigator.ini` as `draw` under
`[plugin_klondike]`.
