"""What the editor asks a language server, and its answers made plain.

The questions are about a place in a text (``TextDocumentPositionParams``):
:func:`position` makes one from a line and an index, in the server's
encoding.  The answers come in several shapes the protocol allows;
:func:`hover_text` and :func:`locations` take any of them and give what the
editor shows -- lines of plain text, and places in files.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from navigator.lib.editor.lsp import protocol

#: The most lines of hover text shown; the rest is cut with an ellipsis.
HOVER_LINES = 30

_FENCE = re.compile(r"^\s*(```|~~~)")


@dataclass(frozen=True, order=True)
class Location:
    """A place a server named: a file, a line, and a character in the
    server's encoding -- an index only once the file's line is known."""

    path: Path
    line: int
    character: int


def position(uri: str, line_text: str, line: int, index: int, encoding: str) -> dict[str, Any]:
    """``TextDocumentPositionParams`` for index *index* of line *line*."""
    return {"textDocument": {"uri": uri},
            "position": {"line": line, "character": protocol.to_character(line_text, index, encoding)}}


def _marked(item: Any) -> str:
    """A ``MarkedString`` or ``MarkupContent``'s text."""
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        return str(item.get("value", ""))
    return ""


def _plain(markdown: str) -> list[str]:
    """Markdown as lines to read in a box: code fences dropped (their code
    kept), a rule as a blank line, ``\\`` escapes undone, runs of blank lines
    one."""
    lines: list[str] = []
    for line in markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        if _FENCE.match(line):
            continue
        stripped = line.strip()
        if stripped in ("---", "***", "___"):
            line = ""
        line = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>])", r"\1", line.rstrip())
        if not line and (not lines or not lines[-1]):
            continue
        lines.append(line)
    while lines and not lines[-1]:
        lines.pop()
    return lines


def hover_text(result: Any) -> str:
    """A ``Hover`` result as plain text, at most :data:`HOVER_LINES` lines;
    "" for none."""
    if not isinstance(result, dict):
        return ""
    contents = result.get("contents")
    parts = contents if isinstance(contents, list) else [contents]
    lines: list[str] = []
    for part in parts:
        text = _marked(part)
        if not text.strip():
            continue
        if lines:
            lines.append("")
        lines.extend(_plain(text))
    if len(lines) > HOVER_LINES:
        lines = lines[:HOVER_LINES - 1] + ["…"]
    return "\n".join(lines)


def _location(item: Any) -> Location | None:
    if not isinstance(item, dict):
        return None
    uri = item.get("targetUri") or item.get("uri")
    span = item.get("targetSelectionRange") or item.get("targetRange") or item.get("range")
    if not isinstance(uri, str) or not isinstance(span, dict):
        return None
    path = protocol.path_of(uri)
    start = span.get("start")
    if path is None or not isinstance(start, dict):
        return None
    try:
        return Location(path, max(0, int(start["line"])), max(0, int(start["character"])))
    except (KeyError, TypeError, ValueError):
        return None


def locations(result: Any) -> list[Location]:
    """A ``Location``, ``Location[]`` or ``LocationLink[]`` result as the
    places in local files it names, in order, each once."""
    items = result if isinstance(result, list) else [result]
    found: list[Location] = []
    for item in items:
        place = _location(item)
        if place is not None and place not in found:
            found.append(place)
    return found
