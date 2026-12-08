"""The fifteen puzzle for Navigator: tiles slid into order, in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`FifteenPlugin`).  The rules are
:mod:`.puzzle`; the window, :mod:`.fifteen_window`; the best games, per board
size, fewest moves first, are kept in its table (:mod:`.fifteen_score`) by
Navigator's ``scores.Board``.
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_fifteen.commands import PlayFifteen
from navigator_plugin_fifteen.fifteen_score import FifteenScore


class FifteenData(Section):
    """``[plugin_fifteen]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_fifteen"
    title = "Fifteen puzzle"

    size: int = Setting(4, doc="The board's size: 3 to 6 tiles a side")


def settings() -> FifteenData:
    return cast(FifteenData, getattr(SETTINGS, FifteenData.name))


class FifteenPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (FifteenData,)
    models = (FifteenScore,)

    def register(self) -> None:
        from navigator_plugin_fifteen.fifteen_window import FifteenWindow

        self.host.register_command(PlayFifteen, self.play)
        self.host.register_key_table(tr("Fifteen puzzle"), FifteenWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("~F~ifteen puzzle"), PlayFifteen)

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_fifteen.fifteen_window import FifteenWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, FifteenWindow):
                desktop.activate(window)
                return
        size = settings().size
        desktop.open(FifteenWindow(size if size in (3, 4, 5, 6) else 4))
