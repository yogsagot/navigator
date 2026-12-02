"""What the editor asks a language server, and its answers made plain.

The questions are about a place in a text (``TextDocumentPositionParams``):
:func:`position` makes one from a line and an index, in the server's
encoding.  The answers come in several shapes the protocol allows;
:func:`hover_text` and :func:`locations` take any of them and give what the
editor shows -- lines of plain text, and places in files.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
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
    #: Edits elsewhere in the text that come with it -- an import -- and the
    #: item as the server sent it, for ``completionItem/resolve``.
    extra: tuple[TextEdit, ...] = ()
    item: Any = field(default=None, compare=False)


def _text(item: dict[str, Any], key: str, default: str) -> str:
    """*item*'s *key* if it is a string, else *default*."""
    value = item.get(key)
    return value if isinstance(value, str) else default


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
            text = _text(item, "insertText", label)
        if item.get("insertTextFormat") == 2:
            text = plain_snippet(text)
        if label in seen:
            continue
        seen.add(label)
        detail = _text(item, "detail", "")
        key = _text(item, "sortText", label)
        match = _text(item, "filterText", label)
        found.append(Completion(label, text, " ".join(detail.split()), start, key, match,
                                tuple(text_edits(item.get("additionalTextEdits"))), item))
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
    listed = chosen.get("parameters")
    parameters: list[Any] = listed if isinstance(listed, list) else []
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


# -- edits ------------------------------------------------------------------------------


@dataclass(frozen=True)
class TextEdit:
    """A ``TextEdit``: from *start* to *end* -- ``(line, character)`` in the
    server's encoding -- replaced by *text*."""

    start: tuple[int, int]
    end: tuple[int, int]
    text: str


def _point(where: Any) -> tuple[int, int]:
    return max(0, int(where["line"])), max(0, int(where["character"]))


def text_edits(items: Any) -> list[TextEdit]:
    """A ``TextEdit[]`` (or ``AnnotatedTextEdit[]``) in the server's order;
    an item that is not one is left out."""
    found: list[TextEdit] = []
    for item in items if isinstance(items, list) else ():
        try:
            span = item["range"]
            text = item["newText"]
            if isinstance(text, str):
                found.append(TextEdit(_point(span["start"]), _point(span["end"]), text))
        except (KeyError, TypeError, ValueError):
            continue
    return found


def workspace_edit(edit: Any) -> tuple[dict[Path, list[TextEdit]], int]:
    """A ``WorkspaceEdit`` as each local file's edits, in order of first
    mention, and how many of its changes cannot be made here -- a file to
    create, rename or delete, or one that is not a local file."""
    found: dict[Path, list[TextEdit]] = {}
    skipped = 0
    if not isinstance(edit, dict):
        return found, skipped
    changes = edit.get("documentChanges")
    if isinstance(changes, list):
        for change in changes:
            if not isinstance(change, dict) or "kind" in change:
                skipped += 1  # create, rename or delete: a file operation
                continue
            document = change.get("textDocument")
            path = protocol.path_of(document.get("uri", "")) if isinstance(document, dict) else None
            if path is None:
                skipped += 1
                continue
            found.setdefault(path, []).extend(text_edits(change.get("edits")))
    elif isinstance(edit.get("changes"), dict):
        for uri, edits in edit["changes"].items():
            path = protocol.path_of(uri) if isinstance(uri, str) else None
            if path is None:
                skipped += 1
                continue
            found.setdefault(path, []).extend(text_edits(edits))
    return {path: edits for path, edits in found.items() if edits}, skipped


@dataclass(frozen=True)
class Action:
    """A code action -- or a bare ``Command`` -- the server offered: its title,
    the edit it makes and the command it runs (either may be None), and the
    whole item, for ``codeAction/resolve``."""

    title: str
    edit: Any = None
    command: Any = None
    preferred: bool = False
    item: Any = None


def code_actions(result: Any) -> list[Action]:
    """A ``(Command | CodeAction)[]`` as :class:`Action`\\ s, preferred ones
    first, those the server marks ``disabled`` left out."""
    found: list[Action] = []
    for item in result if isinstance(result, list) else ():
        if not isinstance(item, dict) or not isinstance(item.get("title"), str) or item.get("disabled"):
            continue
        if isinstance(item.get("command"), str):
            # A bare ``Command``: its own fields are the command.
            found.append(Action(item["title"], None, item, False, item))
            continue
        found.append(Action(item["title"], item.get("edit"), item.get("command"),
                            bool(item.get("isPreferred")), item))
    found.sort(key=lambda action: not action.preferred)
    return found
