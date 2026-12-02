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


# -- completion ---------------------------------------------------------------------

#: Stand-ins for a snippet's escaped ``\\$``, ``\\}`` and ``\\\\`` while it is read.
_ESCAPES = {"\\$": "\ue000", "\\}": "\ue001", "\\\\": "\ue002"}
#: A placeholder holding no other: ``${1:text}``, its default kept.
_PLACEHOLDER = re.compile(r"\$\{\d+:([^${}]*)\}")
#: A choice, ``${1|one,two|}``: its first option; a tab stop, ``$1`` or ``${1}``: nothing.
_CHOICE = re.compile(r"\$\{\d+\|([^|,]*)[^|]*\|\}")
_TAB_STOP = re.compile(r"\$\{\d+\}|\$\d+")


def plain_snippet(text: str) -> str:
    """A snippet's text as typed: each placeholder its default -- nested ones
    from the inside out -- a choice its first option, tab stops gone."""
    for escaped, stand_in in _ESCAPES.items():
        text = text.replace(escaped, stand_in)
    text = _CHOICE.sub(r"\1", text)
    while True:
        inner = _PLACEHOLDER.sub(r"\1", text)
        if inner == text:
            break
        text = inner
    text = _TAB_STOP.sub("", text)
    for escaped, stand_in in _ESCAPES.items():
        text = text.replace(stand_in, escaped[1:])
    return text


@dataclass(frozen=True)
class Completion:
    """One completion the server offered.

    *text* is what goes in; *start*, when the server said where, the
    ``(line, character)`` it replaces from -- else the name before the cursor
    is what it replaces.  *key* sorts, *match* is what typing narrows by.
    """

    label: str
    text: str
    detail: str = ""
    start: tuple[int, int] | None = None
    key: str = ""
    match: str = ""


def completions(result: Any) -> list[Completion]:
    """A ``CompletionList`` or ``CompletionItem[]`` as :class:`Completion`\\ s,
    in the server's sort order, a label offered twice once."""
    items = result.get("items") if isinstance(result, dict) else result
    found: list[Completion] = []
    seen: set[str] = set()
    for item in items if isinstance(items, list) else ():
        if not isinstance(item, dict) or not isinstance(item.get("label"), str):
            continue
        label = item["label"]
        edit = item.get("textEdit")
        start = None
        if isinstance(edit, dict) and isinstance(edit.get("newText"), str):
            text = edit["newText"]
            span = edit.get("range") or edit.get("insert")
            if isinstance(span, dict) and isinstance(span.get("start"), dict):
                try:
                    start = (int(span["start"]["line"]), int(span["start"]["character"]))
                except (KeyError, TypeError, ValueError):
                    start = None
        else:
            text = item.get("insertText") if isinstance(item.get("insertText"), str) else label
        if item.get("insertTextFormat") == 2:
            text = plain_snippet(text)
        if label in seen:
            continue
        seen.add(label)
        detail = item.get("detail") if isinstance(item.get("detail"), str) else ""
        key = item.get("sortText") if isinstance(item.get("sortText"), str) else label
        match = item.get("filterText") if isinstance(item.get("filterText"), str) else label
        found.append(Completion(label, text, " ".join(detail.split()), start, key, match))
    found.sort(key=lambda completion: (completion.key, completion.label))
    return found


def narrowed(offered: list[Completion], prefix: str) -> list[Completion]:
    """The completions whose name starts with *prefix*, case aside -- the
    server may offer more than what is typed takes."""
    if not prefix:
        return list(offered)
    folded = prefix.casefold()
    return [completion for completion in offered if completion.match.casefold().startswith(folded)]


# -- signature help -----------------------------------------------------------------


def signature(result: Any, encoding: str = "utf-16") -> tuple[str, tuple[int, int] | None, str]:
    """A ``SignatureHelp`` result: the active signature's label, where its
    active parameter is in it (``(start, end)``, or None), and the first line
    of its documentation -- ``("", None, "")`` for none."""
    if not isinstance(result, dict):
        return "", None, ""
    signatures = result.get("signatures")
    if not isinstance(signatures, list) or not signatures:
        return "", None, ""
    active = result.get("activeSignature")
    active = active if isinstance(active, int) and 0 <= active < len(signatures) else 0
    chosen = signatures[active]
    if not isinstance(chosen, dict) or not isinstance(chosen.get("label"), str):
        return "", None, ""
    label = chosen["label"]
    parameter = chosen.get("activeParameter", result.get("activeParameter"))
    parameters = chosen.get("parameters") if isinstance(chosen.get("parameters"), list) else []
    span = None
    if isinstance(parameter, int) and 0 <= parameter < len(parameters) and isinstance(parameters[parameter], dict):
        name = parameters[parameter].get("label")
        if isinstance(name, list) and len(name) == 2 and all(isinstance(n, int) for n in name):
            # Offsets into the label, counted as places are (*encoding*).
            span = (protocol.from_character(label, name[0], encoding),
                    protocol.from_character(label, name[1], encoding))
        elif isinstance(name, str) and name:
            at = label.find(name, label.find("(") + 1)
            span = (at, at + len(name)) if at >= 0 else None
    documentation = _marked(chosen.get("documentation"))
    first = next((line for line in _plain(documentation) if line.strip()), "")
    return label, span, first
