"""The editor's split preview: a Markdown or HTML text as F3's *Markup view* shows it.

A departure, asked for: DOS Navigator's editor showed text and nothing else.
*Editor > Options > Split preview* puts this beside the text, the window's
divider between the two (``EditWindow``).  It renders what the editor holds
now -- not the file on the disk -- with the viewer's renderers
(:mod:`navigator.lib.viewer.markdown`, :mod:`~navigator.lib.viewer.html`), on a
thread, a moment after the last change, and paints the layout as Help does.

**It follows the text**: whenever the editor's first line on screen moves,
the preview's first row becomes the first row of the block that line is in
(``Layout.row_for`` over the line's byte offset).  Scrolled on its own -- the
wheel, or its keys while it has the keyboard -- it stays where it was put
until the text's first line moves again.

Only a file whose name the viewer renders as ``markdown`` or ``html``
(:meth:`MarkupView.format_by_name`) is shown; anything else is blank.
"""

from __future__ import annotations

from typing import Any

from navkit.events import KeyEvent, MouseClickEvent
from navkit.i18n import tr
from navkit.reactive import effect, peek, reactive
from navkit.screen import Surface
from navkit.widget import Widget

from navml.background import Background, Outcome
from navigator.lib.viewer.layout import RENDER_LIMIT, line_starts
from navigator.widgets.viewer.file_viewer.helpers import _laid_row

#: Where the preview is rendered: one at a time, the latest the one kept.
_RENDER = Background("nav-edit-preview", workers=1)

#: Seconds after the last change before the text is rendered again.
SETTLE = 0.15

#: Navigator's formats a preview renders: text laid out from the text alone.
#: Not ``pdf`` nor ``image``, which want the file's bytes as written or the
#: terminal's graphics.  A plugin's (``navigator.lib.viewer.registry``) too.
FORMATS = ("markdown", "html", "rst")


def preview_format(path: Any) -> str:
    """The format the preview renders a file in -- one of :data:`FORMATS` or a
    plugin's Markup format -- else ""."""
    from navigator.lib.viewer import registry
    from navigator.widgets.viewer.file_viewer.markup_view import MarkupView

    found = MarkupView.format_by_name(path)
    return found if found in FORMATS or found in registry.MARKUP_FORMATS else ""


def _render(format: str, data: bytes, width: int, unicode: bool) -> Any:
    """On a thread: *data* laid out *width* columns wide, by F3's Markup view's
    own renderer for *format* (``file_viewer.helpers._renderer``)."""
    from navigator.widgets.viewer.file_viewer.helpers import _renderer

    return _renderer(format)(data, width, codec="utf-8", unicode=unicode)


class PreviewView(Widget):
    """The rendered text of an editor's document, kept up with its edits."""

    can_focus = True

    #: The editor whose text is shown.
    target: Any = reactive(None)
    #: Whether it is shown at all: off, nothing is rendered.
    active: bool = reactive(False)
    #: The rendered layout, None until the first lands.
    layout: Any = reactive(None)
    #: The first row and column shown.
    top: int = reactive(0)
    left: int = reactive(0)
    #: Why nothing is shown, when something stopped it.
    problem: str = reactive("")

    parts = ("md", "token")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        #: Each request's number: an answer to any but the last is dropped.
        self._generation = 0
        #: The byte offset of every line of the text last rendered.
        self._starts: list[int] = [0]
        #: The pending render's timer.
        self._timer: Any = None

    def mounted(self) -> None:
        super().mounted()
        effect(self, PreviewView._follow_text)
        effect(self, PreviewView._follow_top)

    def unmounting(self) -> None:
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None
        super().unmounting()

    # -- rendering -------------------------------------------------------------

    def _follow_text(self) -> None:
        """Render again a moment after the text, its name, the width or the
        glyphs change -- while shown."""
        editor = self.target
        if editor is None or not self.active:
            return
        _ = (editor.revision, editor.path, self.width, self.glyphs)
        app = self.application
        if app is None or not app.is_running:
            self.refresh()
            return
        if self._timer is not None:
            self._timer.cancel()

        async def due() -> None:
            self._timer = None
            self.refresh()

        self._timer = app.call_later(SETTLE, due)

    def refresh(self) -> None:
        """Render the editor's text now (on a thread)."""
        editor = peek(self, PreviewView.target)
        if editor is None:
            return
        format = preview_format(editor.path)
        width = max(1, self.width)
        self._generation += 1
        generation = self._generation
        if not format:
            self.layout = None
            self.problem = ""
            return
        data = "\n".join(editor.document.lines).encode("utf-8", errors="replace")
        if len(data) > RENDER_LIMIT:
            self.layout = None
            self.problem = tr("Too large to render")
            return
        starts = line_starts(data)
        _RENDER.run(self, _render, format, data, width, self.glyphs > 1,
                    done=lambda outcome: self._rendered(generation, starts, outcome))

    def _rendered(self, generation: int, starts: list[int], outcome: Outcome) -> None:
        if generation != self._generation:
            return
        if outcome.error is not None:
            self.layout = None
            self.problem = str(outcome.error)
            return
        self.problem = ""
        self._starts = starts
        self.layout = outcome.value
        self._place()

    # -- following the text ----------------------------------------------------

    def _follow_top(self) -> None:
        editor = self.target
        if editor is None:
            return
        _ = editor.top
        self._place()

    def _place(self) -> None:
        """The first row: the block the editor's first line on screen is in."""
        editor = peek(self, PreviewView.target)
        layout = peek(self, PreviewView.layout)
        if editor is None or layout is None or not layout.rows:
            return
        line = min(max(0, editor.top), len(self._starts) - 1)
        self.top = self._clamp(layout.row_for(self._starts[line]))

    def _clamp(self, top: int) -> int:
        layout = self.layout
        rows = len(layout.rows) if layout is not None else 0
        return max(0, min(top, max(0, rows - self.height)))

    def scroll_by(self, rows: int) -> None:
        """The view scrolled by *rows*, kept within the layout."""
        self.top = self._clamp(self.top + rows)

    @property
    def total(self) -> int:
        """The number of rows the rendered layout has, 0 before the first lands."""
        layout = self.layout
        return len(layout.rows) if layout is not None else 0

    # -- keys and the mouse ----------------------------------------------------

    async def on_key(self, event: KeyEvent) -> bool:
        steps = {"up": -1, "down": 1, "pageup": -max(1, self.height - 1), "pagedown": max(1, self.height - 1)}
        for key, step in steps.items():
            if event.matches(key):
                self.scroll_by(step)
                return True
        if event.matches("home"):
            self.top = 0
            return True
        if event.matches("end"):
            self.top = self._clamp(self.total)
            return True
        return False

    async def on_mouse_click(self, event: MouseClickEvent) -> bool:
        if event.is_wheel:
            if event.button in ("wheel_up", "wheel_down"):
                self.scroll_by(-3 if event.button == "wheel_up" else 3)
            return True
        if event.action == "press" and event.button == "left":
            self.focus()
            return True
        return False

    # -- painting ----------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        base = self.style
        surface.fill(0, 0, self.width, self.height, " ", base)
        layout = self.layout
        if layout is None:
            if self.problem:
                surface.draw_text(1, 0, self.problem, base, max(0, self.width - 1))
            return
        looks: dict[Any, Any] = {}
        width, left = self.width, self.left
        for y in range(self.height):
            index = self.top + y
            if index >= len(layout.rows):
                break
            cells, _columns = _laid_row(layout.rows[index], width)
            for column in range(left, min(len(cells), left + width)):
                char, classes, link = cells[column]
                x = column - left
                look = looks.get((classes, link))
                if look is None:
                    look = looks[classes, link] = self._look(classes, link)
                if char == "":
                    if x == 0:
                        surface.set_cell(x, y, " ", look)
                    continue
                if x == width - 1 and column + 1 < len(cells) and cells[column + 1][0] == "":
                    surface.set_cell(x, y, " ", look)
                    continue
                surface.set_cell(x, y, char, look)

    def _look(self, classes: tuple[str, ...], link: str | None) -> Any:
        """F3's: a class's look under ``PreviewView::md``, a code token's
        colour over its block's, a link the terminal's to open (OSC 8)."""
        if "token" in classes:
            cut = classes.index("token")
            look = self.part_style("md", classes=classes[:cut])
            token = self.part_style("token", classes=classes[cut + 1:])
            if token.fg is not None:
                look = look.derive(fg=token.fg)
        elif classes:
            look = self.part_style("md", classes=classes)
        else:
            look = self.style
        return look.derive(link=link) if link else look


__all__ = ["FORMATS", "PreviewView", "preview_format"]
