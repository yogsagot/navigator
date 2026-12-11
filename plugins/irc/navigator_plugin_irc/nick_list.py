"""A channel's members beside its lines: marks, nicks, the away ones dimmed, the ops first."""

from __future__ import annotations

from typing import Any

from navkit.screen import Surface
from navml.widgets.dialog.list_viewer import ListViewer

from navigator_plugin_irc.protocol import ISupport
from navigator_plugin_irc.session import Member

__all__ = ["NickList", "ordered"]


def ordered(members: list[Member] | tuple[Member, ...], support: ISupport) -> tuple[Member, ...]:
    """*members* by rank (``~`` before ``@`` before ``+`` before none), then by name as the server folds it."""
    return tuple(sorted(members, key=lambda member: (support.rank(member.marks), support.fold(member.nick))))


class NickList(ListViewer):
    """The members of the channel the window shows; Enter opens a query (the window's ``QueryNick``)."""

    parts = ListViewer.parts + ("mark", "away")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.page_keys = False

    def row_text(self, index: int, item: Any) -> str:
        return (item.marks[:1] or " ") + item.nick

    def row_tooltip(self, index: int, item: Any) -> str:
        return item.nick + (" " + item.marks if item.marks else "")

    def render_row(self, surface: Surface, y: int, index: int, item: Any) -> None:
        selected = self.row_selected(index)
        look = self.part_style("away" if item.away else "row", selected=selected)
        surface.draw_runs(self.inset, y, [(item.marks[:1] or " ", self.part_style("mark", selected=selected)),
                                          (item.nick, look)], self.inner_width)

    @property
    def nick(self) -> str:
        """The nick under the cursor, or ``""``."""
        found = self.selected
        return found.nick if found is not None else ""

    async def choose(self) -> bool:
        from navigator_plugin_irc.actions import QueryNick

        app = self.application
        if app is not None and self.nick:
            await app.run_command(QueryNick(), start=self)
            return True
        return False
