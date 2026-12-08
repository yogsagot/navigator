"""Mines for Navigator: the minefield game, in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`MinesPlugin`).  The rules are
:mod:`.game`; the window, :mod:`.mines_window`; the best times, per field, are
kept in its table (:mod:`.mines_score`) by Navigator's ``scores.Board``.
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_mines.commands import PlayMines
from navigator_plugin_mines.game import PRESETS, Size, custom
from navigator_plugin_mines.mines_score import MinesScore


class MinesData(Section):
    """``[plugin_mines]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_mines"
    title = "Mines"

    field: str = Setting("beginner", doc="The field: beginner, intermediate, expert or custom")
    width: int = Setting(20, doc="A custom field's width, 5 to 30")
    height: int = Setting(12, doc="A custom field's height, 5 to 16")
    mines: int = Setting(30, doc="A custom field's mines")
    questions: bool = Setting(True, doc="A flag's second right-click makes a question mark")


def settings() -> MinesData:
    return cast(MinesData, getattr(SETTINGS, MinesData.name))


def chosen_size() -> Size:
    """The field the settings name."""
    shown = settings()
    if shown.field in PRESETS:
        return Size(*PRESETS[shown.field])
    return custom(shown.width, shown.height, shown.mines)


class MinesPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (MinesData,)
    models = (MinesScore,)

    def register(self) -> None:
        from navigator_plugin_mines.mines_window import MinesWindow

        self.host.register_command(PlayMines, self.play)
        self.host.register_key_table(tr("Mines"), MinesWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("M~i~nes"), PlayMines)

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_mines.mines_window import MinesWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, MinesWindow):
                desktop.activate(window)
                return
        desktop.open(MinesWindow(chosen_size(), settings().questions))
