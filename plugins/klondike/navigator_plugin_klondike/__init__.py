"""Klondike solitaire for Navigator: the patience game in a window off the ≡ menu.

A plugin (``plugin.toml``'s entry is :class:`KlondikePlugin`).  The rules are
:mod:`.game`; the window, :mod:`.klondike_window`.  The deals played and won,
one or three drawn, are kept in its table (:mod:`.klondike_record`).
"""

from __future__ import annotations

from typing import Any, cast

from navkit.i18n import tr

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_klondike.commands import PlayKlondike
from navigator_plugin_klondike.klondike_record import KlondikeRecord


class KlondikeData(Section):
    """``[plugin_klondike]`` in ``navigator.ini``: what *Setup* sets."""

    name = "plugin_klondike"
    title = "Klondike solitaire"

    draw: int = Setting(1, doc="Cards drawn from the stock at a time: 1 or 3")


def settings() -> KlondikeData:
    return cast(KlondikeData, getattr(SETTINGS, KlondikeData.name))


def record(kind: str, *, won: bool, seconds: int = 0, moves: int = 0) -> None:
    """One deal of *kind* counted as played -- and won, in *seconds* and *moves*, keeping the best of each."""
    row = KlondikeRecord.where(kind=kind).first()
    if row is None:
        row = KlondikeRecord.create(kind=kind, played=0, won=0, best=0, fewest=0)
    row.played += 1
    if won:
        row.won += 1
        row.best = seconds if not row.best else min(row.best, seconds)
        row.fewest = moves if not row.fewest else min(row.fewest, moves)
    row.save()


def records() -> dict[str, dict[str, int]]:
    return {row.kind: {"played": row.played, "won": row.won, "best": row.best, "fewest": row.fewest}
            for row in KlondikeRecord.all()}


class KlondikePlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (KlondikeData,)
    models = (KlondikeRecord,)

    def register(self) -> None:
        from navigator_plugin_klondike.klondike_window import KlondikeWindow

        self.host.register_command(PlayKlondike, self.play)
        self.host.register_key_table(tr("Klondike solitaire"), KlondikeWindow, "game")

    async def start(self, app: Any) -> None:
        self.host.add_menu_item(app.shell.menu.system, tr("~K~londike solitaire"), PlayKlondike)

    async def stop(self, app: Any) -> None:
        """A deal still open with a move made counted as played, as closing its window would."""
        from navigator_plugin_klondike.klondike_window import KlondikeWindow

        for window in app.shell.desktop.windows():
            if isinstance(window, KlondikeWindow):
                window._count_played()

    async def play(self, app: Any, command: Any) -> None:
        from navigator_plugin_klondike.klondike_window import KlondikeWindow

        desktop = app.shell.desktop
        for window in desktop.windows():
            if isinstance(window, KlondikeWindow):
                desktop.activate(window)
                return
        desktop.open(KlondikeWindow(3 if settings().draw == 3 else 1))
