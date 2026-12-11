"""The editor's split preview: a Markdown or HTML text as F3's *Markup view* shows it.

A departure, asked for: DOS Navigator's editor showed text and nothing else.
*Editor > Options > Split preview* shows this pane (``navigator.widgets.editor.panes``)
beside the text, the window's divider between the two (``EditWindow``).  It
renders what the editor holds now -- not the file on the disk -- as F3 renders
it (:func:`navigator.lib.viewer.markup.render`), on a thread, a moment after
the last change, and paints the layout as F3 does (:class:`LayoutView`).

**It follows the text**: whenever the editor's first line on screen moves,
the preview's first row becomes the first row of the block that line is in
(``Layout.row_for`` over the line's byte offset).  Scrolled on its own -- the
wheel, or its keys while it has the keyboard -- it stays where it was put
until the text's first line moves again.

Only a file whose name F3 renders as a text (``markdown``, ``html``, ``ansi`` or
a plugin's format, by :func:`~navigator.lib.viewer.markup.format_for`) is shown.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr
from navkit.reactive import bind, effect, peek, reactive

from navml.background import Background, Outcome
from navigator.lib.viewer import markup
from navigator.lib.viewer.layout import line_starts
from navigator.widgets.viewer.layout_view import LayoutView

#: Where the preview is rendered: one at a time, the latest the one kept.
_RENDER = Background("nav-edit-preview", workers=1)

#: Seconds after the last change before the text is rendered again.
SETTLE = 0.15

#: The pane's name (``navigator.widgets.editor.panes``).
PANE = "preview"


def preview_format(path: Any) -> str:
    """The format the preview renders a file in -- one F3 lays a text out
    in (not a picture) -- else ""."""
    found = markup.format_for(path)
    return found if found and markup.is_text_format(found) else ""


def _render(format: str, data: bytes, width: int, unicode: bool) -> Any:
    """On a thread: *data* laid out *width* columns wide in *format*."""
    return markup.render(format, data, width, unicode=unicode)


class PreviewView(LayoutView):
    """The rendered text of an editor's document, kept up with its edits."""

    #: The editor whose text is shown.
    target: Any = reactive(None)
    #: Whether it is shown at all: off, nothing is rendered.
    active: bool = reactive(False)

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
            self.page = None
            self.problem = ""
            return
        data = "\n".join(editor.document.lines).encode("utf-8", errors="replace")
        if len(data) > markup.limit_for(format):
            self.page = None
            self.problem = tr("Too large to render")
            return
        starts = line_starts(data)
        _RENDER.run(self, _render, format, data, width, self.glyphs > 1,
                    done=lambda outcome: self._rendered(generation, starts, outcome))

    def _rendered(self, generation: int, starts: list[int], outcome: Outcome) -> None:
        if generation != self._generation:
            return
        if outcome.error is not None:
            self.page = None
            self.problem = str(outcome.error)
            return
        self.problem = ""
        self._starts = starts
        self.page = outcome.value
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
        if editor is None:
            return
        line = min(max(0, editor.top), len(self._starts) - 1)
        self.show_offset(self._starts[line])


# -- the pane -------------------------------------------------------------------


def _make(window: Any) -> PreviewView:
    view = PreviewView()
    view.target = window.editor
    view.active = bind(lambda _o: window.pane == PANE and window.shows_text)
    return view


def _refusal(editor: Any) -> str:
    _ = editor.revision  # a Save as may give the text another name
    return "" if preview_format(editor.path) else tr("Only for Markdown and HTML files")


#: Whether :func:`install` has run.
_INSTALLED = False


def install() -> None:
    """The split preview, a pane of the editor's (and its *Split* option)."""
    global _INSTALLED
    if _INSTALLED:
        return
    _INSTALLED = True
    from navigator.widgets.editor import option_items, panes

    panes.register_pane(PANE, _make, refusal=_refusal)
    option_items.add_editor_option(option_items.preview_option)


__all__ = ["PANE", "PreviewView", "install", "preview_format"]
