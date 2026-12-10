"""What plugins add to the text (not DN's), and the editor's face towards them.

A mixin of :class:`FileEditor` (``navkit.widget.Mixin``): methods only; its state,
keys and ``checks`` are in ``file_editor.py``.

- **Extensions** (:mod:`navigator.lib.editor.extensions`): one of each kind
  that wants the text, on its buffer, made by :meth:`follow_extensions` --
  called whenever a text is taken up, shared, resumed, renamed or this editor
  put on the desktop -- and dropped by the last view to leave the text.
- **Marks**: what they report on places in the text, underlined by
  ``Painting.render``, the worst on a line beside its number (``LineGutter``),
  each one's message the tooltip over it (:meth:`tooltip_at`).
- **Services**: what an extension does with the editor, public and kept so --
  where the cursor is and going somewhere (:meth:`position`, :meth:`go_to`),
  the block (:meth:`selection`), edits as one undo step (:meth:`replace`),
  where on the screen the cursor is (:meth:`cursor_screen`), a text beside the
  cursor (:meth:`show_beside`) or in passing (:meth:`say`), and the editor on
  another file (:meth:`editor_for`).
"""

from __future__ import annotations

import os
import weakref
from pathlib import Path
from typing import TYPE_CHECKING, Any

from navkit.hooks import HOOKS

from navigator.lib.editor import columns, extensions
from navigator.lib.editor.document import Pos, shifted
from navigator.lib.plugins import hooks as _hooks  # noqa: F401 -- declares editor.opened, editor.closed

# The surface is a stub with no module of its own, by design (navml.surface).
# pyright: reportMissingModuleSource=false
if TYPE_CHECKING:
    from navigator.widgets.editor.file_editor.file_editor_surface import FileEditor as _Base
else:
    from navkit.widget import Mixin as _Base


#: The texts ``editor.opened`` was fired for, until ``editor.closed`` is.
_ANNOUNCED: weakref.WeakSet[Any] = weakref.WeakSet()


def same_file(one: Path | None, other: Path | None) -> bool:
    """Whether two names are one file's, by name alone (no disk)."""
    if one is None or other is None:
        return False
    return os.path.normpath(os.path.abspath(one)) == os.path.normpath(os.path.abspath(other))


class Extending(_Base):
    """What plugins add to the text (not DN's), and the editor's face towards them."""

    # -- extensions ------------------------------------------------------------------------

    def mounted(self) -> None:
        """Gives the text its extensions (:meth:`follow_extensions`) once the editor is on the desktop."""
        # A window takes its text up before it is on the desktop, with no
        # application to run anything on: done once it is.
        super().mounted()
        self.follow_extensions()

    def follow_extensions(self) -> None:
        """Each registered extension made for the text or dropped from it, as
        its ``wants`` and the text's name now say.  Called whenever either may
        have changed; an extension that changed its own mind calls it too.
        Made only on a running desktop; dropped at any time."""
        buffer = self.buffer
        path = self.path
        for name, extension in list(buffer.extensions.items()):
            kind = extensions.EXTENSIONS.get(name)
            if kind is None or extension.path != path or not self._wanted(kind):
                self._drop_extension(name)
        app = self.application
        if app is None or not app.is_running:
            return
        if buffer not in _ANNOUNCED:
            _ANNOUNCED.add(buffer)
            HOOKS.fire("editor.opened", editor=self, path=path)
        made = False
        for name, kind in list(extensions.EXTENSIONS.items()):
            if name in buffer.extensions or not self._wanted(kind):
                continue
            extension = kind(buffer, path)
            buffer.extensions[name] = extension
            made = True
            try:
                extension.opened(self)
            except Exception as error:
                extensions.report(error, extension, "opened")
        if made:
            extensions.refresh(buffer)

    def _wanted(self, kind: Any) -> bool:
        try:
            return bool(kind.wants(self))
        except Exception as error:
            extensions.report(error, kind, "wants")
            return False

    def _drop_extension(self, name: str) -> None:
        extension = self.buffer.extensions.pop(name, None)
        if extension is None:
            return
        try:
            extension.closed()
        except Exception as error:
            extensions.report(error, extension, "closed")
        extensions.refresh(self.buffer)

    def leave_extensions(self) -> None:
        """This view leaves its text: the last view to leave it drops its extensions."""
        buffer = self.buffer
        if any(view is not self for view in buffer.views):
            return
        for name in list(buffer.extensions):
            self._drop_extension(name)
        if buffer in _ANNOUNCED:
            _ANNOUNCED.discard(buffer)
            HOOKS.fire("editor.closed", editor=self, path=self.path)

    def extension(self, name: str) -> Any:
        """The text's extension registered as *name*, or None."""
        return self.buffer.extensions.get(name)

    def view_state(self, name: str, make: Any) -> Any:
        """What extension *name* keeps for this view (not its text, which the
        extension itself is for): ``make()`` the first time it is asked."""
        found = self.extension_state.get(name)
        if found is None:
            found = self.extension_state[name] = make()
        return found

    # -- marks -------------------------------------------------------------------------------

    @property
    def marks(self) -> tuple[Any, ...]:
        """What the text's extensions say about places in it now, in the text's order."""
        return extensions.marks_of(self.buffer) if self.buffer.extensions else ()

    def marks_on(self, line: int) -> list[Any]:
        """The marks that touch line *line*."""
        return [mark for mark in self.marks if mark.start.line <= line <= mark.end.line]

    def mark_at(self, line: int, index: int) -> Any:
        """The worst mark at index *index* of line *line*, or None."""
        lines = self.document.lines
        length = len(lines[line]) if 0 <= line < len(lines) else 0
        found = [mark for mark in self.marks_on(line) if mark.covers(line, index, length)]
        return min(found, key=extensions.rank) if found else None

    def mark_text(self, mark: Any) -> str:
        """``12:5 message (source)``: a mark as its tooltip says it."""
        source = f" ({mark.source})" if getattr(mark, "source", "") else ""
        column = self.column_of(mark.start) + 1 if mark.start.line < len(self.document) else 1
        return f"{mark.start.line + 1}:{column} {mark.message}{source}"

    # -- what is said on hovering ------------------------------------------------------------

    def tooltip_at(self, x: int, y: int) -> str:
        """At the cursor, the last text :meth:`show_beside` put there; over a
        mark, what it says."""
        beside = self.beside_here()
        if beside and self.cursor_position() == (x, y):
            return beside
        if self.buffer.extensions and 0 <= y < len(self.visible_rows()):
            line, col = self.cell_at(x, y)
            if 0 <= line < len(self.document):
                index, past = columns.index_at(self.document.lines[line], col, self.tab_size)
                mark = None if past else self.mark_at(line, index)
                if mark is not None:
                    return self.mark_text(mark)
        return super().tooltip_at(x, y)

    def show_beside(self, text: Any) -> None:
        """*text* (a string, or ``navkit.tooltip.Markup``) beside the cursor as
        its tooltip, until the cursor moves or the text changes."""
        self._beside = (self.line, self.col, self.revision, text)
        app = self.application
        if app is not None and app.focused is self:
            app.show_focus_tooltip()

    def beside_here(self) -> Any:
        """What :meth:`show_beside` last put beside the cursor, while the cursor
        and the text are where it was put; else ""."""
        beside = self._beside
        if beside is None or beside[:3] != (self.line, self.col, self.revision):
            return ""
        return beside[3]

    def say(self, text: str, title: str = "") -> None:
        """*text* said in passing (a toast), the text keeping the keyboard."""
        app = self.application
        shell = getattr(app, "shell", None)
        if shell is not None and hasattr(shell, "toast"):
            shell.toast(text, title=title)

    # -- places --------------------------------------------------------------------------------

    def position(self) -> Pos:
        """Where the cursor is, as a place in the text."""
        return self._pos()

    def column_of(self, pos: Pos) -> int:
        """The screen column *pos* is drawn at on its line."""
        return self._column(pos)

    def go_to(self, pos: Pos, *, focus: bool = True) -> None:
        """The cursor to *pos*, held within the text -- and the keyboard here,
        unless *focus* is false."""
        lines = self.document.lines
        line = max(0, min(pos.line, len(lines) - 1))
        self._moved()
        self._go(Pos(line, max(0, min(pos.index, len(lines[line])))))
        if focus:
            self.focus()

    def selection(self) -> tuple[Pos, Pos] | None:
        """The stream block, start to end, while one is marked and shown; None
        otherwise (and for a column block)."""
        if self.column_block is not None or self.block_hidden:
            return None
        return self.block

    def cursor_screen(self) -> tuple[int, int]:
        """The cursor's cell on the screen: where a box beside it goes."""
        x, y = self.cursor_cell()
        ox, oy = self.offset()
        return ox + self.x + x, oy + self.y + y

    # -- edits -----------------------------------------------------------------------------------

    def replace(self, edits: list[tuple[Pos, Pos, str]], *, main: int | None = None) -> None:
        """Each ``(start, end, text)`` in *edits* made -- every place read
        against the text as it stands now -- as one undo step: from the last
        back, two at one place in the order given, each text's line breaks
        made the file's own.  The cursor ends after edit *main*'s text when one
        is named, else where it was, carried along."""
        if not edits:
            return
        order = sorted(range(len(edits)), key=lambda n: (edits[n][0], n), reverse=True)
        cursor: Pos | None = None if main is not None else self._pos()
        newline = self.document.newline
        self._moved()
        self._begin()
        for number in order:
            start, end, text = edits[number]
            if end > start:
                self.buffer.delete(start, end)
                if cursor is not None:
                    cursor = shifted(cursor, "delete", start, end)
            if text:
                stop = self.buffer.insert(start, text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", newline))
                if cursor is not None:
                    cursor = shifted(cursor, "insert", start, stop)
            else:
                stop = start
            if number == main:
                cursor = stop
        self._end()
        lines = self.document.lines
        assert cursor is not None
        line = min(cursor.line, len(lines) - 1)
        self._go(Pos(line, min(cursor.index, len(lines[line]))))

    # -- other files -------------------------------------------------------------------------------

    async def editor_for(self, path: Path | None) -> Any:
        """The editor on *path*: this one, one already open (brought to the
        front), or one opened now; None when it cannot be -- said.

        In a window that keeps its files together -- one with
        ``keeps_files`` and ``open_file(path)``, the projects plugin's -- the
        file's tab instead, in the same window (the one it has, or a new one),
        and the editor is this one, showing it, as an IDE's go-to-definition
        does."""
        if path is None or same_file(path, self.path):
            return self
        window: Any = self.parent
        if getattr(window, "keeps_files", False):
            return window.editor if await window.open_file(path) else None
        app = self.application
        desktop = getattr(getattr(app, "shell", None), "desktop", None)
        if desktop is None:
            return None
        from navigator.widgets.editor.file_editor.file_editor import FileEditor

        for window in desktop.windows():
            editor = getattr(window, "editor", None)
            if isinstance(editor, FileEditor) and same_file(editor.path, path):
                desktop.activate(window)
                return editor
        from navigator.lib.config.file_history import open_editor

        try:
            window = await open_editor(desktop, path)
        except OSError as error:
            self.say(f"{path}: {error.strerror or error}")
            return None
        return getattr(window, "editor", None)

    def open_editors(self) -> list[Any]:
        """This editor and every other on the desktop."""
        from navigator.widgets.editor.file_editor.file_editor import FileEditor

        found = [self]
        desktop = getattr(getattr(self.application, "shell", None), "desktop", None)
        if desktop is not None:
            found += [window.editor for window in desktop.windows()
                      if isinstance(getattr(window, "editor", None), FileEditor) and window.editor is not self]
        return found

    def bring_forward(self) -> None:
        """This editor's window to the front, and the keyboard here."""
        desktop = getattr(getattr(self.application, "shell", None), "desktop", None)
        if desktop is not None and self.parent is not None and self.parent.parent is not None:
            desktop.activate(self.parent)
        self.focus()


__all__ = ["Extending", "same_file"]
