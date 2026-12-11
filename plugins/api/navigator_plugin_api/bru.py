"""Bruno's ``.bru`` language: a request, a folder or a collection as plain text, read and written back.

A ``.bru`` file is a run of **blocks**, each a name and a body in braces (or,
for a list, brackets)::

    meta {
      name: Get users
      type: http
      seq: 1
    }

    get {
      url: {{baseUrl}}/users
      body: none
      auth: bearer
    }

    headers {
      Accept: application/json
      ~X-Debug: 1
    }

    body:json {
      {"page": 1}
    }

    vars:secret [
      token
    ]

Three kinds of body: a **dictionary** of ``key: value`` lines (a ``~`` before a
key marks the line disabled), **text** (``body:json``, ``script:*``, ``tests``,
``docs``: the lines as written, two blanks of indent taken off), and a **list**
(``vars:secret``).  Which is which goes by the block's name (:data:`TEXT_BLOCKS`,
:data:`LIST_BLOCKS`; anything else is a dictionary).

**A file is written back as it was read** wherever it was not changed: each
block keeps the text it was read from, and the white space before it, and only a
block given a new value (:meth:`BruFile.set`) is written afresh.  So a Bruno
collection's ``script`` and ``tests`` blocks -- which this plugin never runs --
and anything it does not know survive every save byte for byte.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable

#: Blocks whose body is text, not ``key: value`` lines.
TEXT_BLOCKS = frozenset({
    "body:json", "body:text", "body:xml", "body:sparql", "body:graphql", "body:graphql:vars",
    "script:pre-request", "script:post-response", "tests", "docs",
})
#: Blocks whose body is a list of names in brackets.
LIST_BLOCKS = frozenset({"vars:secret"})

_HEAD = re.compile(r"^([A-Za-z][\w:-]*)\s*([{\[])\s*$")
INDENT = "  "


class BruError(ValueError):
    """A ``.bru`` text that cannot be read: what, and on which line (1-based)."""

    def __init__(self, message: str, line: int) -> None:
        super().__init__(f"line {line}: {message}")
        self.line = line


@dataclass
class Entry:
    """One ``key: value`` line of a dictionary block; *enabled* False for a ``~`` line."""

    key: str
    value: str
    enabled: bool = True


@dataclass
class Block:
    """One block: its *name*, its parsed body -- a list of :class:`Entry`, a
    ``str`` or a list of names -- and what it was read from."""

    name: str
    value: list[Entry] | str | list[str]
    #: The white space before the block in the file, kept for writing back.
    before: str = ""
    #: The block's text as read (head to closing brace); "" once changed.
    raw: str = ""

    @property
    def kind(self) -> str:
        """``text``, ``list`` or ``dict``."""
        return kind_of(self.name)


def kind_of(name: str) -> str:
    """The kind of body block *name* has: ``text``, ``list`` or ``dict``."""
    if name in TEXT_BLOCKS:
        return "text"
    if name in LIST_BLOCKS:
        return "list"
    return "dict"


@dataclass
class BruFile:
    """A ``.bru`` text as blocks, written back unchanged where it was not changed."""

    blocks: list[Block] = field(default_factory=list)
    #: What follows the last block (a final newline, mostly).
    tail: str = "\n"
    #: The file's line ending: ``"\r\n"`` for one read with CR LF.
    newline: str = "\n"

    def get(self, name: str) -> Block | None:
        """The first block called *name*, or None."""
        return next((block for block in self.blocks if block.name == name), None)

    def names(self) -> list[str]:
        """Every block's name, in order."""
        return [block.name for block in self.blocks]

    def dict(self, name: str, *, enabled_only: bool = False) -> list[Entry]:
        """Block *name*'s entries (none when there is no such block)."""
        block = self.get(name)
        if block is None or not isinstance(block.value, list):
            return []
        entries = [entry for entry in block.value if isinstance(entry, Entry)]
        return [entry for entry in entries if entry.enabled] if enabled_only else entries

    def value(self, name: str, key: str, default: str = "") -> str:
        """The value of enabled *key* in dictionary block *name*, else *default*."""
        return next((entry.value for entry in self.dict(name) if entry.key == key and entry.enabled), default)

    def text(self, name: str) -> str:
        """Text block *name*'s text, "" when there is none."""
        block = self.get(name)
        return block.value if block is not None and isinstance(block.value, str) else ""

    def set(self, name: str, value: list[Entry] | str | list[str] | None, *, after: str | None = None) -> None:
        """Block *name* given *value* (written afresh), made if there is none --
        after block *after* when it is there, else at the end; None removes it."""
        found = self.get(name)
        if value is None:
            if found is not None:
                self.blocks.remove(found)
            return
        if found is not None:
            if found.value != value:
                found.value = value
                found.raw = ""
            return
        block = Block(name, value, before="\n\n" if self.blocks else "")
        anchor = self.get(after) if after else None
        if anchor is not None:
            self.blocks.insert(self.blocks.index(anchor) + 1, block)
        else:
            self.blocks.append(block)

    def set_entry(self, name: str, key: str, value: str, *, after: str | None = None) -> None:
        """Key *key* of dictionary block *name* set to *value* (enabled), the others kept."""
        entries = [Entry(entry.key, entry.value, entry.enabled) for entry in self.dict(name)]
        for entry in entries:
            if entry.key == key:
                entry.value, entry.enabled = value, True
                break
        else:
            entries.append(Entry(key, value))
        self.set(name, entries, after=after)

    def dumps(self) -> str:
        """The text: each block as read, unless changed, in its place."""
        parts = []
        for block in self.blocks:
            parts.append(block.before)
            parts.append(block.raw or render_block(block.name, block.value))
        text = "".join(parts) + self.tail
        return text.replace("\n", self.newline) if self.newline != "\n" else text


# -- reading ---------------------------------------------------------------------------


def loads(text: str) -> BruFile:
    """*text* read as blocks; :class:`BruError` where it is not ``.bru``.

    What lies between blocks is kept exactly (:attr:`Block.before`,
    :attr:`BruFile.tail`), and so is a CR LF file's line ending: an unchanged
    file is written back as it was read."""
    newline = "\r\n" if "\r\n" in text else "\n"
    text = text.replace("\r\n", "\n")
    lines = text.split("\n")
    starts, offset = [], 0
    for line in lines:
        starts.append(offset)
        offset += len(line) + 1
    found = BruFile(tail="", newline=newline)
    previous_end = 0
    number = 0
    while number < len(lines):
        line = lines[number]
        if not line.strip():
            number += 1
            continue
        head = _HEAD.match(line)
        if head is None:
            raise BruError(f"expected a block such as 'meta {{', found {line.strip()!r}", number + 1)
        name, opener = head.group(1), head.group(2)
        closer = "}" if opener == "{" else "]"
        start = number
        number += 1
        while number < len(lines) and lines[number].rstrip() != closer:
            number += 1
        if number >= len(lines):
            raise BruError(f"block {name!r} is never closed with {closer!r}", start + 1)
        begin, end = starts[start], starts[number] + len(lines[number])
        body = lines[start + 1:number]
        found.blocks.append(Block(name, _body(name, body, start + 2), before=text[previous_end:begin],
                                  raw=text[begin:end]))
        previous_end = end
        number += 1
    found.tail = text[previous_end:]
    return found


def _body(name: str, lines: list[str], first: int) -> list[Entry] | str | list[str]:
    kind = kind_of(name)
    if kind == "text":
        return "\n".join(line[len(INDENT):] if line.startswith(INDENT) else line.lstrip() for line in lines)
    if kind == "list":
        return [item.strip().rstrip(",") for item in lines if item.strip().rstrip(",")]
    entries = []
    for offset, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        enabled = not stripped.startswith("~")
        if not enabled:
            stripped = stripped[1:]
        if stripped.startswith("'") and "':" in stripped[1:]:
            # A quoted key holds a colon (or blanks at its ends): up to its closing quote.
            close = stripped.index("':", 1)
            key, colon, value = stripped[:close + 1], ":", stripped[close + 2:]
        else:
            key, colon, value = stripped.partition(":")
        if not colon:
            raise BruError(f"expected 'key: value' in block {name!r}, found {line.strip()!r}", first + offset)
        entries.append(Entry(_unquote(key.strip()), value.strip(), enabled))
    return entries


def _unquote(key: str) -> str:
    if len(key) >= 2 and key[0] == key[-1] == "'":
        return key[1:-1]
    return key


# -- writing ---------------------------------------------------------------------------


def render_block(name: str, value: list[Entry] | str | list[str]) -> str:
    """Block *name* with *value*, as Bruno writes it."""
    kind = kind_of(name)
    if kind == "text":
        assert isinstance(value, str)
        body = "\n".join(INDENT + line if line else "" for line in value.split("\n")) if value else ""
        return f"{name} {{\n{body}\n}}" if body else f"{name} {{\n}}"
    if kind == "list":
        items = [str(item) for item in value]
        return f"{name} [\n" + "".join(f"{INDENT}{item}\n" for item in items) + "]"
    lines = []
    for entry in value:
        assert isinstance(entry, Entry)
        key = f"'{entry.key}'" if (":" in entry.key or entry.key != entry.key.strip()) else entry.key
        lines.append(f"{INDENT}{'' if entry.enabled else '~'}{key}: {entry.value}")
    return f"{name} {{\n" + "".join(line + "\n" for line in lines) + "}"


def dumps(blocks: Iterable[tuple[str, list[Entry] | str | list[str]]]) -> str:
    """A new ``.bru`` text of *blocks*, blank lines between them."""
    return "\n\n".join(render_block(name, value) for name, value in blocks) + "\n"


__all__ = ["Block", "BruError", "BruFile", "Entry", "INDENT", "LIST_BLOCKS", "TEXT_BLOCKS", "dumps", "kind_of",
           "loads", "render_block"]
