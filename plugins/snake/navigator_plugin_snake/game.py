"""Snake's rules: a snake crossing a field, turning as told, growing by what it eats, ending when it runs into a
wall or itself.  No widgets; the caller gives the randomness and the time (:meth:`Game.tick`)."""

from __future__ import annotations

import random
from collections import deque

#: The field, in cells (each drawn two columns wide): its window fits the 22 rows an 80x25 screen's desktop has.
WIDTH, HEIGHT = 30, 17

#: Milliseconds a step, by speed 1 to 9.
DELAYS = (400, 330, 270, 220, 180, 145, 115, 90, 70)

#: (row, column) a step, by direction.
STEPS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left"}

#: How many turns are kept ahead of the snake: two quick ones (down, then left) both count.
TURNS_AHEAD = 2


class Game:
    """One game.  It waits for the first turn (:attr:`started`); then each :meth:`tick` that adds up to a step's
    delay moves it one cell."""

    def __init__(self, speed: int = 5, walls: bool = True, rng: random.Random | None = None,
                 width: int = WIDTH, height: int = HEIGHT) -> None:
        self.speed = max(1, min(9, speed))
        self.walls = walls
        self.width, self.height = width, height
        self.rng = rng or random.Random()
        row, col = height // 2, width // 4
        #: Head first.
        self.snake: deque[tuple[int, int]] = deque([(row, col), (row, col - 1), (row, col - 2)])
        self.direction = "right"
        self.turns: deque[str] = deque()
        self.score = 0
        self.eaten = 0
        self.started = False
        self.paused = False
        self.over = False
        self.won = False
        self._elapsed = 0
        self.food: tuple[int, int] | None = None
        self._place_food()

    @property
    def delay(self) -> int:
        return DELAYS[self.speed - 1]

    @property
    def length(self) -> int:
        return len(self.snake)

    @property
    def running(self) -> bool:
        return self.started and not self.paused and not self.over

    def turn(self, direction: str) -> None:
        """*direction* queued (the first one starts the game); one back onto the snake, or the way it is already
        going, is ignored."""
        if self.over or direction not in STEPS:
            return
        if self.paused:
            self.paused = False
        last = self.turns[-1] if self.turns else self.direction
        if direction in (last, OPPOSITE[last]):
            self.started = True
            return
        if len(self.turns) < TURNS_AHEAD:
            self.turns.append(direction)
        self.started = True

    def toggle_pause(self) -> None:
        if self.started and not self.over:
            self.paused = not self.paused

    def tick(self, milliseconds: int) -> bool:
        """Time passing: whether the snake moved."""
        if not self.running:
            return False
        self._elapsed += milliseconds
        if self._elapsed < self.delay:
            return False
        self._elapsed = 0
        self.step()
        return True

    def step(self) -> None:
        """One cell on: a turn taken if one is waiting, food eaten (the snake one longer), or the end."""
        if self.over:
            return
        if self.turns:
            self.direction = self.turns.popleft()
        step_row, step_col = STEPS[self.direction]
        row, col = self.snake[0]
        row, col = row + step_row, col + step_col
        if self.walls:
            if not (0 <= row < self.height and 0 <= col < self.width):
                self.over = True
                return
        else:
            row, col = row % self.height, col % self.width
        eating = (row, col) == self.food
        # The tail moves on unless the snake grows, so the head may take the cell it leaves.
        body = list(self.snake) if eating else list(self.snake)[:-1]
        if (row, col) in body:
            self.over = True
            return
        self.snake.appendleft((row, col))
        if eating:
            self.eaten += 1
            self.score += self.speed * (2 if self.walls else 1)
            self._place_food()
        else:
            self.snake.pop()

    def _place_food(self) -> None:
        taken = set(self.snake)
        free = [(r, c) for r in range(self.height) for c in range(self.width) if (r, c) not in taken]
        if not free:
            self.food = None
            self.over = self.won = True
            return
        self.food = self.rng.choice(free)
