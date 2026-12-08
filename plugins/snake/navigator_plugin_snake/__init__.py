"""Snake for Navigator: a snake steered round a field, growing by what it eats, in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`SnakePlugin`).  The rules are
:mod:`.game`; the window, :mod:`.snake_window`; the best games, with walls and
without, are kept in its table (:mod:`.snake_score`) by Navigator's
``scores.Board``.
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_snake.commands import PlaySnake
from navigator_plugin_snake.snake_score import SnakeScore


class SnakeData(Section):
    """``[plugin_snake]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_snake"
    title = "Snake"

    speed: int = Setting(5, doc="How fast the snake goes: 1 (slowest) to 9")
    walls: bool = Setting(True, doc="The field's edge is a wall; off, the snake comes out the far side")


def settings() -> SnakeData:
    return cast(SnakeData, getattr(SETTINGS, SnakeData.name))


class SnakePlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (SnakeData,)
    models = (SnakeScore,)

    def register(self) -> None:
        from navigator_plugin_snake.snake_window import SnakeWindow

        self.host.register_command(PlaySnake, self.play)
        self.host.register_key_table(tr("Snake"), SnakeWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("S~n~ake"), PlaySnake)

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_snake.snake_window import SnakeWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, SnakeWindow):
                desktop.activate(window)
                return
        shown = settings()
        desktop.open(SnakeWindow(shown.speed, shown.walls))
