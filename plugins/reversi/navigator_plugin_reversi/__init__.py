"""Reversi for Navigator: against the computer at three strengths or another person, in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`ReversiPlugin`).  The rules are
:mod:`.game`; the computer, :mod:`.ai`; the window, :mod:`.reversi_window`.  The
games won, lost and drawn against the computer are kept in its table
(:mod:`.reversi_record`).
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_reversi.commands import PlayReversi
from navigator_plugin_reversi.game import DARK, LIGHT
from navigator_plugin_reversi.reversi_record import ReversiRecord


class ReversiData(Section):
    """``[plugin_reversi]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_reversi"
    title = "Reversi"

    opponent: str = Setting("computer", doc="Who you play: computer, or people (two at one keyboard)")
    strength: str = Setting("normal", doc="The computer's strength: easy, normal or strong")
    you_play: str = Setting("dark", doc="Your side against the computer: dark (moves first) or light")


def settings() -> ReversiData:
    return cast(ReversiData, getattr(SETTINGS, ReversiData.name))


def chosen_computer() -> int | None:
    """The side the computer plays, or None for two people."""
    shown = settings()
    if shown.opponent != "computer":
        return None
    return LIGHT if shown.you_play != "light" else DARK


def record(strength: str, outcome: str) -> None:
    """One game against the computer at *strength* counted: *outcome* is ``wins``, ``losses`` or ``draws``."""
    row = ReversiRecord.where(kind=strength).first()
    if row is None:
        counts = {"wins": 0, "losses": 0, "draws": 0}
        counts[outcome] = 1
        ReversiRecord.create(kind=strength, **counts)
        return
    setattr(row, outcome, getattr(row, outcome) + 1)
    row.save()


def records() -> dict[str, dict[str, int]]:
    return {row.kind: {"wins": row.wins, "losses": row.losses, "draws": row.draws} for row in ReversiRecord.all()}


class ReversiPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (ReversiData,)
    models = (ReversiRecord,)

    def register(self) -> None:
        from navigator_plugin_reversi.reversi_window import ReversiWindow

        self.host.register_command(PlayReversi, self.play)
        self.host.register_key_table(tr("Reversi"), ReversiWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("Re~v~ersi"), PlayReversi)

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_reversi.reversi_window import ReversiWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, ReversiWindow):
                desktop.activate(window)
                return
        desktop.open(ReversiWindow(chosen_computer(), settings().strength))


__all__ = ["DARK", "LIGHT", "ReversiPlugin", "chosen_computer", "record", "records", "settings"]
