"""The menu bar's *ROOT*, before the clock, while root access is open.

Not DN's: DOS refused no one (``navigator.lib.system.elevate``).  While the
root helper runs, a step refused permission -- a panel's read, the quick
view's -- may go to root without asking again, so the screen says so, the
way a shell's ``#`` prompt does.  Utilities > *Close root access* ends it,
and so does a click on the mark (asked for).

**Its tooltip says what the mark means and how it ends** -- after System
Setup's idle minutes, or at once from the menu -- since a bare ``ROOT`` says
neither.
"""

from __future__ import annotations

from typing import Any

from navkit import commands, tooltip
from navkit.bidi import display_width
from navkit.events import MouseClickEvent
from navkit.i18n import tr, tr_n
from navkit.reactive import computed, reactive
from navkit.screen import Surface
from navkit.tooltip import with_keys
from navkit.widget import Widget

from navigator.settings import SETTINGS
from navigator.widgets.shell.commands import CloseRootAccess, ToggleRootAccess


def caption() -> str:
    """The mark's text: ``ROOT``, translated, between two blanks."""
    return f" {tr('ROOT')} "


class RootMark(Widget):
    """`` ROOT `` while :attr:`open`, which the application sets from
    ``ELEVATION.running`` once a second (a thread starts and ends the helper)."""

    #: Whether root access is open.
    open: bool = reactive(False)

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.height = 1

    @computed
    def natural_width(self) -> int:
        """As wide as :func:`caption`, in the language of the day."""
        return display_width(caption())

    def tooltip_at(self, x: int, y: int) -> str:
        """What *ROOT* means, when it closes by itself, and how to close it now."""
        lines = [tr("Root access is open"),
                 tr("A step refused permission is done again as root without asking")]
        minutes = SETTINGS.system.root_timeout
        if minutes > 0:
            lines.append(tr_n("It closes after {n} idle minute", "It closes after {n} idle minutes", minutes))
        # The menu's own captions, so the path reads as the menu does in any language.
        path = " > ".join(caption.replace("~", "") for caption in (tr("~U~tilities"), tr("Close ~r~oot access")))
        close = tr("Click, or {menu}, to close it now").format(menu=path)
        app = self.application
        key = (commands.key_for(app, CloseRootAccess) or commands.key_for(app, ToggleRootAccess)) if app is not None else None
        lines.append(with_keys(close, commands.key_label(key) if key else ""))
        return tooltip.lines(*lines)

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        """A press closes root access, as Utilities > *Close root access* does."""
        if event.action != "press" or event.button != "left":
            return False
        app = self.application
        if app is not None and self.open:
            await app.run_command(CloseRootAccess())
        return True

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, caption(), self.style)
