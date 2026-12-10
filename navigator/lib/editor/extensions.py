"""What a plugin adds to the editor's texts: :class:`EditorExtension`.

A departure, as everything a plugin adds is: DOS Navigator's editor knew only
itself.  An extension is a class; registered (``Host.register_editor_extension``,
or :func:`register`), **one instance follows each text** it wants -- one per
:class:`~navigator.lib.editor.buffer.EditBuffer`, so the views of a text
(Window > *New view*) share it, as they share the undo history.  The editor
(:class:`~navigator.widgets.editor.file_editor.file_editor.FileEditor`) makes
and drops the instances, and tells each, on the loop:

- :meth:`~EditorExtension.opened` when a view of the text, on a running
  desktop, finds :meth:`~EditorExtension.wants` saying yes, and
  :meth:`~EditorExtension.closed` when the last view leaves the text, or
  ``wants`` says no, or the text takes another name (Save as) -- after which a
  new instance is made for the new name if it is wanted;
- :meth:`~EditorExtension.changed` after every edit, undo's and redo's
  included, with a :class:`TextChange` carrying the text put in or taken out;
- :meth:`~EditorExtension.typed` after a character is typed, and
  :meth:`~EditorExtension.saved` once the text is on the disk.

What an extension reports on the text it gives as **marks**
(:meth:`~EditorExtension.marks`): each with a place, a severity and a message,
underlined in the text, the worst on a line shown beside its number (*Line
numbers*), the message the tooltip over it.  Changed, they are shown once the
extension calls :meth:`~EditorExtension.refresh` -- from any task.

What one raises is reported (``navkit.hooks``) and the editor goes on.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar, Protocol, Sequence

from navigator.lib.editor.document import Pos

if TYPE_CHECKING:
    from navigator.lib.editor.buffer import EditBuffer

#: The severities a mark may have, the worst first.
SEVERITIES = ("error", "warning", "information", "hint")


@dataclass(frozen=True)
class TextChange:
    """One primitive edit, as :meth:`EditorExtension.changed` hears it.

    *kind* is ``"insert"`` or ``"delete"``, or ``"endings"`` (every line
    ending changed, the lines not) or ``"replace"`` (the whole text read
    again) with both places at the start.  *start* is where it began; *end*
    where the inserted text ends, or where the deleted text ended before it
    was taken out.  *text* is what was put in or taken out (lines joined with
    ``"\\n"``), empty for the whole-text kinds."""

    kind: str
    start: Pos
    end: Pos
    text: str = ""


class MarkLike(Protocol):
    """What the editor reads of a mark: :class:`Mark` has it, and so may a
    class of the extension's own."""

    start: Pos
    end: Pos
    message: str
    source: str

    @property
    def kind(self) -> str:
        """One of :data:`SEVERITIES`: how it is drawn beside the line's number."""
        ...

    def covers(self, line: int, index: int, length: int) -> bool:
        """Whether index *index* of line *line* (*length* long) is in it (:func:`covers`)."""
        ...


@dataclass(frozen=True)
class Mark:
    """A place in the text an extension says something about: from *start* to
    *end*, its *kind* -- one of :data:`SEVERITIES` -- and *message*, with the
    *source* that said it.  An empty range marks the character it stands on."""

    start: Pos
    end: Pos
    kind: str
    message: str
    source: str = ""

    def covers(self, line: int, index: int, length: int) -> bool:
        """Whether index *index* of line *line* (*length* long) is in it.  An
        empty range takes the character it stands on, or the line's last."""
        return covers(self, line, index, length)


def covers(mark: Any, line: int, index: int, length: int) -> bool:
    """Whether index *index* of line *line* (*length* long) is in *mark*'s
    range; an empty range takes the character it stands on, or the line's last."""
    if mark.start == mark.end:
        if line != mark.start.line:
            return False
        at = mark.start.index if mark.start.index < length else max(0, length - 1)
        return index == at
    return mark.start <= Pos(line, index) < mark.end


def rank(mark: Any) -> int:
    """How bad *mark* is: 0 for an error, up to 3 for a hint."""
    kind = mark.kind
    return SEVERITIES.index(kind) if kind in SEVERITIES else 0


class EditorExtension:
    """What a plugin keeps beside one text; subclass it and register the class.

    Made by the editor with the text's buffer and its name (None for a text
    never saved) when :meth:`wants` says so; every method has a default that
    does nothing, so a subclass overrides what it needs.
    """

    #: The name it was registered under (``Host`` prefixes it with the plugin's).
    name: ClassVar[str] = ""

    def __init__(self, buffer: EditBuffer, path: Path | None) -> None:
        #: The text, its document and its views (``buffer.views``).
        self.buffer = buffer
        #: The text's name when this was made; a new name makes a new instance.
        self.path = path

    @classmethod
    def wants(cls, editor: Any) -> bool:
        """Whether *editor*'s text gets one: asked when a view takes a text up,
        is put on the desktop, or the text is renamed, and whenever
        :func:`follow` is called.  Cheap and on the loop: no disk.  Yes by default."""
        return True

    def opened(self, editor: Any) -> None:
        """Made for *editor*'s text, *editor* being the view that asked.  Work
        that waits goes on a task (``editor.spawn``)."""

    def closed(self) -> None:
        """Dropped: the last view left the text, :meth:`wants` said no, or
        the text took another name."""

    def changed(self, change: TextChange) -> None:
        """The text changed; :attr:`buffer` holds it as it is now."""

    def typed(self, editor: Any, char: str) -> None:
        """*char* was typed in *editor* -- after it went into the text."""

    def saved(self, editor: Any) -> None:
        """The text is on the disk as it stands, saved from *editor*."""

    def marks(self) -> Sequence[MarkLike]:
        """What it says about places in the text now, in the text's order."""
        return ()

    def refresh(self) -> None:
        """Every view of the text paints again: :meth:`marks`, or anything
        else a view shows of this, changed.  Safe from any task on the loop."""
        refresh(self.buffer)


#: The extensions registered, by name, in the order registered.
EXTENSIONS: dict[str, type[EditorExtension]] = {}
#: Who registered each, by name ("" for Navigator).
OWNERS: dict[str, str] = {}


def register(name: str, cls: type[EditorExtension], *, owner: str = "") -> str:
    """*cls* follows every text it wants from now on, as *name*.  The texts
    open already get one the next time their editors look (:func:`follow`)."""
    if not (isinstance(cls, type) and issubclass(cls, EditorExtension)):
        raise TypeError(f"{cls!r} is not an EditorExtension subclass")
    if name in EXTENSIONS:
        taken = OWNERS.get(name)
        raise ValueError(f"an editor extension {name!r} is registered already" + (f" by {taken}" if taken else ""))
    cls.name = name
    EXTENSIONS[name] = cls
    OWNERS[name] = owner
    return name


def unregister(name: str) -> None:
    """*name* no longer follows new texts; the texts that have one keep it
    until they close (a plugin is never unloaded while Navigator runs)."""
    EXTENSIONS.pop(name, None)
    OWNERS.pop(name, None)


def report(error: Exception, extension: Any, what: str) -> None:
    """*error*, raised by *extension*'s *what*, reported for its owner."""
    from navkit.hooks import HOOKS

    name = getattr(extension, "name", "") or type(extension).__name__
    HOOKS.report(error, f"editor extension {name} ({OWNERS.get(name) or 'Navigator'}): {what}")


def tell(buffer: EditBuffer, what: str, *args: Any) -> None:
    """Each of *buffer*'s extensions' *what* called with *args*; one that
    raises is reported and the rest still hear it."""
    for extension in list(buffer.extensions.values()):
        try:
            getattr(extension, what)(*args)
        except Exception as error:
            report(error, extension, what)


def marks_of(buffer: EditBuffer) -> tuple[Any, ...]:
    """Every mark *buffer*'s extensions give, in the text's order."""
    found: list[Any] = []
    for extension in list(buffer.extensions.values()):
        try:
            found.extend(extension.marks())
        except Exception as error:
            report(error, extension, "marks")
    if len(buffer.extensions) > 1:
        found.sort(key=lambda mark: (mark.start, mark.end, rank(mark)))
    return tuple(found)


def refresh(buffer: EditBuffer) -> None:
    """Every view of *buffer* paints again -- woken, since this may be called
    from a task rather than while a batch of events is handled."""
    from navkit.events import WakeEvent

    app = None
    for view in buffer.views:
        view.marks_seen += 1
        app = app or view.application
    if app is not None and app.is_running:
        app.post_event(WakeEvent())


__all__ = [
    "EXTENSIONS", "EditorExtension", "Mark", "MarkLike", "SEVERITIES", "TextChange", "covers", "marks_of", "rank",
    "refresh", "register", "tell", "unregister",
]
