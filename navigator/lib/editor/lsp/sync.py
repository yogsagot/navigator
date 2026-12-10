"""One text open on a language server, and what the server says is wrong with it.

A :class:`TextSync` belongs to the text's editor extension (one per
``EditBuffer``, so the views of one text -- Window > *New view* -- share it, as
they share the undo history).  It hears every edit through :meth:`TextSync.changed` and

- sends the whole text a moment after the last edit (:data:`CHANGE_DELAY`),
  the version number being how many edits the text has had;
- keeps the server's :class:`Problem`\\ s on their text as it is edited --
  shifted as a block's ends are (``document.shifted``) -- until the server
  reports again.  A report made on a text edited since is dropped: another
  is on its way for the text sent after.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable

from navigator.lib.editor.document import Pos, shifted
from navigator.lib.editor.lsp import protocol

if TYPE_CHECKING:
    from navigator.lib.editor.buffer import EditBuffer
    from navigator.lib.editor.extensions import TextChange
    from navigator.lib.editor.lsp.client import LanguageClient

#: Seconds after the last edit before the text is sent.
CHANGE_DELAY = 0.15

#: The protocol's ``DiagnosticSeverity``, by number.
ERROR, WARNING, INFORMATION, HINT = 1, 2, 3, 4
SEVERITY_NAMES = {ERROR: "error", WARNING: "warning", INFORMATION: "information", HINT: "hint"}


@dataclass(frozen=True)
class Problem:
    """A diagnostic: from *start* to *end* in the text, its severity, what it says."""

    start: Pos
    end: Pos
    severity: int
    message: str
    source: str = ""
    code: str = ""
    #: The diagnostic as the server sent it, handed back with a code action
    #: request (its ``data`` especially); its range is not kept up to date.
    raw: Any = field(default=None, compare=False)

    @property
    def kind(self) -> str:
        """``error``, ``warning``, ``information`` or ``hint``: its style's class."""
        return SEVERITY_NAMES.get(self.severity, "error")

    def moved(self, kind: str, start: Pos, end: Pos) -> Problem:
        """The problem where it is after an edit (as :func:`~navigator.lib.editor.document.shifted` moves a place),
        its end staying put for text inserted right at it."""
        first = shifted(self.start, kind, start, end)
        last = shifted(self.end, kind, start, end, stay=True)
        return Problem(first, max(first, last), self.severity, self.message, self.source, self.code, self.raw)

    def covers(self, line: int, index: int, length: int) -> bool:
        """Whether index *index* of line *line* (*length* long) is in it.  An
        empty range takes the character it stands on, or the line's last."""
        if self.start == self.end:
            if line != self.start.line:
                return False
            at = self.start.index if self.start.index < length else max(0, length - 1)
            return index == at
        return Pos(line, index) >= self.start and Pos(line, index) < self.end


class TextSync:
    """The text of one buffer, open on one server."""

    def __init__(self, client: LanguageClient, buffer: EditBuffer, path: Path, language: str,
                 notify: Callable[[], None] | None = None) -> None:
        self.client = client
        self.buffer = buffer
        self.path = path
        self.uri = protocol.uri_of(path)
        self.language = language
        #: Called with no arguments when :attr:`problems` change: the views repaint.
        self.notify = notify
        #: How many edits the text has had; the version the server is told.
        self.version = 0
        #: The version last sent.
        self.sent = 0
        #: What the server last said, on the text as it is now, in order.
        self.problems: tuple[Problem, ...] = ()
        self._timer: asyncio.TimerHandle | None = None
        self.closed = False

    def _text(self) -> str:
        document = self.buffer.document
        return protocol.clean("".join(line + ending for line, ending in zip(document.lines, document.endings)))

    # -- what the server is told ----------------------------------------------------

    def open(self) -> None:
        """Tell the server the document is open, with its whole text, and register it with the client."""
        self.client.documents[self.uri] = self
        self.sent = self.version
        self.client.notify("textDocument/didOpen", {"textDocument": {
            "uri": self.uri, "languageId": self.language, "version": self.version, "text": self._text(),
        }})

    def flush(self) -> None:
        """The text as it is now, if it has changed since it was last sent."""
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None
        if self.closed or self.sent == self.version:
            return
        self.sent = self.version
        if self.client.change_kind == 0 and self.client.state == "ready":
            return
        self.client.notify("textDocument/didChange", {
            "textDocument": {"uri": self.uri, "version": self.version},
            "contentChanges": [{"text": self._text()}],
        })

    def saved(self) -> None:
        """The text is on disk as it stands: ``didSave``."""
        if self.closed:
            return
        self.flush()
        wanted, with_text = self.client.save_kind
        if not wanted:
            return
        params: dict[str, Any] = {"textDocument": {"uri": self.uri}}
        if with_text:
            params["text"] = self._text()
        self.client.notify("textDocument/didSave", params)

    def close(self) -> None:
        """No editor shows the text any more: ``didClose``, and the edits no
        longer heard."""
        if self.closed:
            return
        self.closed = True
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None
        if self.client.documents.get(self.uri) is self:
            del self.client.documents[self.uri]
            self.client.notify("textDocument/didClose", {"textDocument": {"uri": self.uri}})
        self._set(())

    # -- following the edits -----------------------------------------------------------

    def changed(self, change: TextChange) -> None:
        """An edit made to the text (``EditorExtension.changed``)."""
        if not self.closed:
            self._follow(change.kind, change.start, change.end)

    def _follow(self, kind: str, start: Pos, end: Pos) -> None:
        self.version += 1
        if kind == "replace":
            self._set(())
        elif kind in ("insert", "delete") and self.problems:
            self.problems = tuple(problem.moved(kind, start, end) for problem in self.problems)
        if self._timer is not None:
            self._timer.cancel()
            self._timer = None
        try:
            loop = asyncio.get_running_loop()
        except RuntimeError:
            return  # no loop: sent at the next flush
        self._timer = loop.call_later(CHANGE_DELAY, self.flush)

    # -- what the server says ----------------------------------------------------------

    def published(self, params: dict[str, Any]) -> None:
        """``textDocument/publishDiagnostics`` for this text."""
        version = params.get("version")
        if isinstance(version, int) and version != self.version:
            return  # made on a text edited since
        if version is None and self.sent != self.version:
            return  # edits not sent yet: the report cannot be about this text
        lines = self.buffer.document.lines
        encoding = self.client.encoding
        problems = []
        for item in params.get("diagnostics") or ():
            try:
                problems.append(self._problem(item, lines, encoding))
            except (KeyError, TypeError, ValueError):
                continue
        problems.sort(key=lambda problem: (problem.start, problem.end, problem.severity))
        self._set(tuple(problems))

    @staticmethod
    def _problem(item: dict[str, Any], lines: list[str], encoding: str) -> Problem:
        span = item["range"]

        def place(where: dict[str, Any]) -> Pos:
            line = int(where["line"])
            if line >= len(lines):
                return Pos(len(lines) - 1, len(lines[-1]))
            line = max(0, line)
            return Pos(line, protocol.from_character(lines[line], int(where["character"]), encoding))

        start, end = place(span["start"]), place(span["end"])
        severity = item.get("severity") or ERROR
        if severity not in SEVERITY_NAMES:
            severity = ERROR
        code = item.get("code")
        return Problem(start, max(start, end), int(severity), str(item.get("message", "")).strip(),
                       str(item.get("source") or ""), "" if code is None else str(code), item)

    def _set(self, problems: tuple[Problem, ...]) -> None:
        if problems == self.problems:
            return
        self.problems = problems
        if self.notify is not None:
            self.notify()
