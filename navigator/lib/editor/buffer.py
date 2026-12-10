"""Edits, and taking them back: ``TFileEditor``'s text and ``UndoInfo``.

Every change goes through :meth:`EditBuffer.insert` or :meth:`EditBuffer.delete`,
and each records what it did in the open *group*.  Undo takes back a whole
group and puts the cursor where the group began.  **Typing merges**: a run of
characters inserted one after another, or deleted by one Backspace or Del
after another, is one group, as DN's ``udInsChar``/``udDelChar`` records
merged -- so one undo takes back a word typed, not a letter.

**Modified is a save point, not a counter.**  DN counted edits (``UndoTimes``)
and cleared ``Modified`` when undo brought the count back to zero; here
:meth:`EditBuffer.mark_saved` remembers which group was on top, and the text
is modified whenever another one is.  An undo past the save point followed by a
new edit makes the saved state unreachable, and says so.

**Redo** puts back what undo took, group by group, until a new edit is made:
recording a change empties :attr:`EditBuffer.redo_stack`.  A departure -- DN
had no redo; Borland's IDE did, on Shift+Alt+Backspace.  Redoing up to the
save point leaves the text unmodified again.

**A whole-text change is one swap** (:meth:`EditBuffer.swap`): converting
every line ending, choosing the encoding to save in, or reading the bytes
again in another -- a departure, asked for, as the bottom frame's markers
are.  The change keeps the text's :class:`State` before and after (copies of
the lists, which share their strings), and undo and redo put one or the other
back.  Listeners hear ``"endings"`` when the lines stayed what they were and
``"replace"`` when they did not.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from navigator.lib.editor.document import Document, Pos, split_text


@dataclass(frozen=True)
class State:
    """Everything a whole-text change may change."""

    lines: list[str]
    endings: list[str]
    newline: str
    encoding: str

    @classmethod
    def of(cls, document: Document) -> State:
        """*document*'s text as it is now, copied."""
        return cls(list(document.lines), list(document.endings), document.newline, document.encoding)


@dataclass
class Change:
    """One primitive edit: text inserted at a place, or taken out from it --
    or, for ``"swap"``, the whole text's state before and after."""

    kind: str  # "insert", "delete" or "swap"
    at: Pos
    text: str
    before: State | None = None
    after: State | None = None


@dataclass
class Group:
    """Changes undone together, and where the cursor was before them."""

    before: tuple[int, int]
    merge: str | None = None
    changes: list[Change] = field(default_factory=list)


#: The save point when the saved text can no longer be reached by undoing.
_LOST = object()
#: :meth:`EditBuffer.mark_saved` with no point: the text as it is.
_NOW = object()


class EditBuffer:
    """A document, the edits made to it, and whether it has changed since saved."""

    def __init__(self, document: Document | None = None):
        self.document = document if document is not None else Document()
        self.undo_stack: list[Group] = []
        #: Groups undone, the last undone on top; any new change empties it.
        self.redo_stack: list[Group] = []
        self._open: Group | None = None
        self._saved: object = None  # the top group when last saved; None: empty stack
        #: Called after every primitive change, undo's included, with
        #: ``"insert"`` or ``"delete"`` and where it began and ended -- a
        #: delete's end being where the text it took out had ended.  What
        #: holds places in the text (a block) follows the edits through it.
        self.listeners: list[Callable[[str, Pos, Pos], None]] = []
        #: The editors showing this text, in the order they took it up: more
        #: than one is Window > *New view* (not DN's).  Plain objects, never
        #: reactive; each editor joins and leaves it itself.
        self.views: list[Any] = []
        #: The view whose edit the listeners are hearing now -- set by it just
        #: before it edits, so the others know the edit is not theirs.
        self.editing: Any = None
        #: What plugins keep beside this text, by name
        #: (:class:`navigator.lib.editor.extensions.EditorExtension`), shared by
        #: its views as the undo history is; each hears every change after the
        #: listeners do.  The views make and drop them.
        self.extensions: dict[str, Any] = {}

    # -- grouping ----------------------------------------------------------------

    def begin(self, cursor: tuple[int, int], merge: str | None = None) -> None:
        """Start a group, or go on with the open one if *merge* says so.

        *merge* names a kind of edit that runs together -- ``"type"``,
        ``"back"``, ``"del"`` -- and the open group continues only while the
        same kind follows it and the save point is not the open group.
        """
        top = self.undo_stack[-1] if self.undo_stack else None
        if (merge is not None and top is not None and top is self._open
                and top.merge == merge and top is not self._saved):
            return
        self._open = Group(cursor, merge)
        self.undo_stack.append(self._open)

    def end(self) -> None:
        """Close the open group; the next edit starts another."""
        if self._open is None:
            return
        if not self._open.changes:
            self.undo_stack.remove(self._open)
            self._open = None
        elif self._open.merge is None:
            self._open = None

    def seal(self) -> None:
        """No later edit may merge into what is open: a cursor move does this."""
        self.end()
        self._open = None

    # -- the two edits -----------------------------------------------------------

    def insert(self, at: Pos, text: str) -> Pos:
        """Insert *text* at *at*, recorded for undo and told to the listeners; where it ends."""
        if not text:
            return at
        end = self.document.insert(at, text)
        self._record(Change("insert", at, text))
        self._tell("insert", at, end, text)
        return end

    def delete(self, start: Pos, end: Pos) -> str:
        """Delete the text between *start* and *end* (either order), recorded for undo and told to the listeners;
        the text deleted."""
        if start == end:
            return ""
        if end < start:
            start, end = end, start
        text = self.document.delete(start, end)
        self._record(Change("delete", start, text))
        self._tell("delete", start, end, text)
        return text

    def swap(self, after: State, cursor: tuple[int, int]) -> None:
        """Make the text *after*, as one undo step of its own."""
        before = State.of(self.document)
        self.seal()
        self.begin(cursor)
        self._record(Change("swap", Pos(*cursor), "", before, after))
        self.end()
        self._apply(before, after)

    def _apply(self, old: State, new: State) -> None:
        document = self.document
        document.lines[:] = new.lines
        document.endings[:] = new.endings
        document.newline = new.newline
        document.encoding = new.encoding
        document.counts.clear()
        document.counts.update(new.endings[:-1])
        document.counts.pop("", None)
        kind = "endings" if old.lines == new.lines else "replace"
        self._tell(kind, Pos(0, 0), Pos(0, 0))

    def _tell(self, kind: str, start: Pos, end: Pos, text: str = "") -> None:
        for listener in self.listeners:
            listener(kind, start, end)
        if self.extensions:
            from navigator.lib.editor.extensions import TextChange, tell

            tell(self, "changed", TextChange(kind, start, end, "\n".join(split_text(text)[0]) if text else ""))

    def _record(self, change: Change) -> None:
        self.redo_stack.clear()
        if self._open is None:
            self._open = Group((change.at.line, 0))
            self.undo_stack.append(self._open)
        self._open.changes.append(change)

    # -- taking it back ----------------------------------------------------------

    @property
    def can_undo(self) -> bool:
        """Whether there is a change to undo."""
        return any(group.changes for group in self.undo_stack)

    def undo(self) -> tuple[int, int] | None:
        """Take back the last group; return the cursor it began at, or None."""
        self.seal()
        while self.undo_stack and not self.undo_stack[-1].changes:
            self.undo_stack.pop()
        if not self.undo_stack:
            return None
        group = self.undo_stack.pop()
        document = self.document
        for change in reversed(group.changes):
            if change.kind == "swap":
                self._apply(change.after, change.before)
            elif change.kind == "insert":
                end = _end_of(change.at, change.text)
                document.delete(change.at, end)
                self._tell("delete", change.at, end, change.text)
            else:
                end = document.insert(change.at, change.text)
                self._tell("insert", change.at, end, change.text)
        self.redo_stack.append(group)
        return group.before

    @property
    def can_redo(self) -> bool:
        """Whether there is an undone change to redo."""
        return bool(self.redo_stack)

    def redo(self) -> Pos | None:
        """Make the last group undone again; return where its last change ended, or None."""
        self.seal()
        if not self.redo_stack:
            return None
        group = self.redo_stack.pop()
        document = self.document
        at = group.changes[0].at
        for change in group.changes:
            if change.kind == "swap":
                self._apply(change.before, change.after)
                at = document.clamp(change.at)
            elif change.kind == "insert":
                at = document.insert(change.at, change.text)
                self._tell("insert", change.at, at, change.text)
            else:
                end = _end_of(change.at, change.text)
                document.delete(change.at, end)
                self._tell("delete", change.at, end, change.text)
                at = change.at
        self.undo_stack.append(group)
        return at

    # -- saving ------------------------------------------------------------------

    @property
    def modified(self) -> bool:
        """Whether the text differs from what :meth:`mark_saved` last recorded."""
        top = self.undo_stack[-1] if self.undo_stack else None
        return top is not self._saved

    def save_point(self) -> object:
        """What :meth:`mark_saved` is to be told once a save started now lands.

        The text as it is now: a save runs on a thread, and what is typed
        meanwhile was not written.
        """
        self.seal()
        return self.undo_stack[-1] if self.undo_stack else None

    def mark_saved(self, point: object = _NOW) -> None:
        """The text as it was at *point* -- by default, now -- is what is on disk.

        A *point* undone while its save ran is no state the text can come
        back to but by redoing it, so it stays the point only while redo still
        holds it.
        """
        if point is _NOW:
            point = self.save_point()
        elif point is not None and not any(
                group is point for group in (*self.undo_stack, *self.redo_stack)):
            point = _LOST
        self._saved = point


def _end_of(start: Pos, text: str) -> Pos:
    """Where *text* inserted at *start* ends."""
    lines, _ = split_text(text)
    if len(lines) == 1:
        return Pos(start.line, start.index + len(lines[0]))
    return Pos(start.line + len(lines) - 1, len(lines[-1]))
