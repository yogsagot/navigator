# Reversi

A board game for two sides, dark and light. Play against the computer, or against another person at the same
keyboard. Choose `≡ > Games > Reversi`.

## The rules

Each move puts a disc of your colour on an empty square so that it traps a straight line (across, down or
diagonal) of the other side's discs between it and another disc of yours. Every disc trapped turns over to your
colour. Dark moves first. A side with no move passes; when neither side can move, the game is over and the side
with more discs wins.

## Playing

The squares where you can move are marked with a small dot.

| Key | What it does |
|---|---|
| Arrows | Move the cursor |
| `Enter`, `Space` | Play on the cursor's square |
| `Ctrl+Z`, `Alt+Backspace` | Undo: against the computer, back to your last move |
| `F2` | A new game |
| `F4` | Your record against the computer |
| `F5` | Setup |
| `Esc` | Close the window |

A click on a square plays there. The discs of each side are counted over the board. Under it the window says
whose move it is, which square the computer played, when a side passes, and who won. The computer's last move is
shown on a different colour.

## Record

The games you have won, lost and drawn against the computer are kept for each strength.

## Setup

| Choice | What it does |
|---|---|
| Opponent | The computer, or another person (you take turns at the keyboard) |
| Strength | Easy (looks one move ahead, and is not always right), Normal (three moves ahead), Strong (thinks up to a second a move, as far ahead as it gets) |
| You play | Dark, which moves first, or Light |

OK starts a new game. They are kept in `navigator.ini` under `[plugin_reversi]`.
