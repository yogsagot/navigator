# Snake

Steer a snake round a field to its food. Each bite makes it one longer and scores; running into the wall or into
itself ends the game. Choose `≡ > Games > Snake`.

## Playing

The game waits for the first arrow key. Then the snake keeps going the way it was last turned:

| Key | What it does |
|---|---|
| Arrows | Turn. Two quick turns are both kept, so a tight U-turn works; turning straight back is ignored |
| `Space`, `F3` | Pause, or go on (an arrow goes on too) |
| `F2` | A new game |
| `F4` | The best scores |
| `F5` | Setup |
| `Esc` | Close the window |

The game pauses by itself whenever you switch to another window. The score, the snake's length, the speed and the
best score so far are shown over the field. Fill the whole field and you win.

## Scoring

A bite scores the speed (1 to 9), twice that with walls on: faster and harder games score more.

## Best scores

The ten best games are kept, with walls and without apart. A game good enough for the list asks for your name.

## Setup

| Choice | What it does |
|---|---|
| Speed | 1 (slowest) to 9 |
| Walls | On, the field's edge ends the game. Off, the snake comes out the far side (and scores half) |

OK starts a new game. Both are kept in `navigator.ini` under `[plugin_snake]` (`speed`, `walls`).
