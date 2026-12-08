"""Syntax highlighting: DOS Navigator's ``DN.HGL`` and ``DoHighlite``, by Pygments.

DN's editor coloured a text when ``DN.HGL`` had a ``FILES`` mask for it
(``InitEditorHighLight`` in ``MACRO.PAS``), and ``DoHighlite``
(``MICROED.PAS``) found comments, quoted strings, symbols and numbers in each
line on its own.  Here **Pygments lexes, in token mode**, and the widgets
paint each token through the stylesheet part ``::token``, whose classes are
the pieces of the token's type (:func:`classes_of`): ``Comment.Single`` is
``::token.comment.single``.  ``navigator.nss`` gives comments, strings,
numbers and symbols DN's four slots, [164], [190], [191] and [189];
everything else stays normal text, keywords included, as DN left them.

Departures: Pygments' lexers stand for ``DN.HGL``'s comment and keyword
lists, so a construct running over several lines -- a C comment, a Python
triple-quoted string -- is coloured whole, where DN saw one line at a time;
and ``highlight.ini`` (:data:`navigator.lib.config.associations.HIGHLIGHT`) stands for
``DN.HGL`` itself, a mask per section naming a Pygments lexer, plus the
``[#!]`` section for files known by their first line.  A section carries
``DN.HGL``'s editor options too (:data:`EDITOR_KEYS`, :meth:`Rules.editor_defaults`),
under ``navigator.ini``'s ``[editor]`` names.

Nothing here touches anything reactive: the lexing runs on a thread, and
:func:`read_rules` reads the file.  Pygments itself is imported only when a
file is first lexed.
"""

from __future__ import annotations

import configparser
import fnmatch
import os
import re
import threading
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Sequence

from navigator.lib.config import associations
from navigator.lib.config.associations import HIGHLIGHT, TEMPLATES, path_of
from navigator.lib.appearance.filetypes import patterns

#: A coloured stretch of text: start, end (exclusive) and the token's classes.
#: String indices in a line for the editor, byte offsets in the file for the
#: viewer.
Span = tuple[int, int, tuple[str, ...]]

#: What ``lexer`` may say besides a Pygments name: no colours at all, or
#: Pygments' own guess from the file's name.
NONE, AUTO = "none", "auto"

#: The editor's and the viewer's *File type* menu: each group, by a name its
#: caption is found under, and its languages, as a caption and the lexer name :func:`lexer_for` is given for it.  A
#: departure -- DN chose a ``DN.HGL`` section by mask alone -- and a short
#: list rather than every lexer Pygments has, so each group's box fits a
#: 24-row screen; ``highlight.ini`` reaches the rest.  The captions are names
#: and are not translated; the groups' are (:mod:`navigator.widgets.editor.file_type_menu`).
FILE_TYPES: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = (
    ("programming", (
        ("C", "c"), ("C++", "cpp"), ("C#", "csharp"), ("D", "d"), ("Go", "go"),
        ("Java", "java"), ("Kotlin", "kotlin"), ("Rust", "rust"), ("Swift", "swift"),
        ("Pascal", "delphi"), ("Fortran", "fortran"), ("Haskell", "haskell"),
        ("Scala", "scala"), ("Zig", "zig"), ("Dart", "dart"), ("Assembler", "nasm"),
    )),
    ("scripting", (
        ("Python", "python"), ("Perl", "perl"), ("R", "r"), ("Ruby", "ruby"), ("PHP", "php"),
        ("Lua", "lua"), ("Tcl", "tcl"), ("Shell", "bash"), ("Fish", "fish"),
        ("PowerShell", "powershell"), ("Batch", "batch"), ("JavaScript", "javascript"),
        ("TypeScript", "typescript"), ("Awk", "awk"), ("Vim script", "vim"),
    )),
    ("markup", (
        ("HTML", "html"), ("XML", "xml"), ("CSS", "css"), ("SCSS", "scss"),
        ("Markdown", "markdown"), ("reStructuredText", "rst"), ("TeX", "latex"),
        ("YAML", "yaml"), ("JSON", "json"), ("TOML", "toml"), ("NSS", "nss"), ("NML", "nml"),
    )),
    ("misc", (
        ("INI", "ini"), ("SQL", "sql"), ("Diff", "diff"), ("Makefile", "make"),
        ("CMake", "cmake"), ("Dockerfile", "docker"), ("Nginx", "nginx"),
        ("Apache", "apacheconf"), ("Properties", "properties"), ("Gettext", "po"),
        ("Systemd", "systemd"),
    )),
)


#: The editor keys a ``highlight.ini`` section may carry, under ``navigator.ini``'s
#: ``[editor]`` names, and what each reads as: DN.HGL's ``HIGHLIGHT``,
#: ``AUTOINDENT``, ``AUTOBRACKETS``, ``BACKUNINDENTS``, ``H_LINE``/``H_ROW``,
#: ``H_COLUMN``, ``AUTOWRAP``, ``WRAPJUSTIFY``, ``LEFTMARGIN``, ``RIGHTMARGIN``,
#: ``PARAGRAPH`` and ``FORCECRLF``/``FORCECR``/``FORCELF`` as one ``line_ending``
#: (``InitEditorHighLight``, ``MACRO.PAS``).  A departure: DN's ``AUTOWRAP``
#: set ``AutoJustify`` and its ``WRAPJUSTIFY`` ``AutoWrap``, the wrong way
#: round; here each does what its name says.
EDITOR_KEYS: dict[str, type] = {
    "syntax_highlight": bool, "auto_indent": bool, "auto_brackets": bool,
    "backspace_unindents": bool, "highlight_line": bool, "highlight_column": bool,
    "autowrap": bool, "justify_on_wrap": bool,
    # Not DN.HGL's: *Tab characters*, what Tab types (``[editor] insert_tabs``).
    "insert_tabs": bool, "line_numbers": bool, "soft_wrap": bool,
    "left_margin": int, "right_margin": int, "paragraph": int,
    "line_ending": str,
}

#: What ``line_ending`` may say: DN's ``ForcedCRLF``, a key of ``NEWLINES``.
LINE_ENDINGS = ("crlf", "cr", "lf")

_BOOLEANS = configparser.ConfigParser.BOOLEAN_STATES


def _editor_value(key: str, text: str) -> Any:
    """*text* as *key*'s value, or None when it does not read -- ignored, as
    DN's ``MakeValue`` left a value it could not read."""
    kind = EDITOR_KEYS[key]
    text = text.strip().lower()
    if kind is bool:
        return _BOOLEANS.get(text)
    if kind is int:
        return int(text) if text.isdigit() else None
    return text if text in LINE_ENDINGS else None


def _editor_keys(items: Any) -> dict[str, Any]:
    """A section's editor keys that read; an unknown key or a bad value is left out."""
    found = {}
    for key, text in items:
        if key in EDITOR_KEYS:
            value = _editor_value(key, text)
            if value is not None:
                found[key] = value
    return found


@dataclass(frozen=True)
class Rules:
    """``highlight.ini`` as read: what lexes which file."""

    #: Each mask section's patterns and the lexer it names, in file order.
    masks: tuple[tuple[tuple[str, ...], str], ...] = ()
    #: ``[#!]``: an interpreter's name and its lexer.
    shebangs: tuple[tuple[str, str], ...] = ()
    #: ``[*]``'s lexer, for a file nothing above names: :data:`AUTO` or :data:`NONE`.
    fallback: str = AUTO
    #: Each mask section's patterns and the editor keys it sets, in file order.
    editor: tuple[tuple[tuple[str, ...], tuple[tuple[str, Any], ...]], ...] = ()
    #: ``[*]``'s editor keys: DN.HGL's ``DEFAULT``.
    editor_fallback: tuple[tuple[str, Any], ...] = ()

    def editor_defaults(self, file_name: str) -> dict[str, Any]:
        """The editor keys for *file_name*: each from the first section whose
        mask takes the name and that sets it, else ``[*]``'s.

        A departure: DN took the first matching ``FILES`` section whole and
        stopped.  Here a key a section leaves out is looked for further down,
        as ``lexer`` is, so a user's ``[*.txt;*.md]`` below the template's
        ``[*.txt]`` (which names only a lexer) is reached.  Where every section sets every key, the two agree.
        """
        name = file_name.lower()
        found: dict[str, Any] = {}
        for masks, keys in self.editor:
            if any(fnmatch.fnmatchcase(name, mask.lower()) for mask in masks):
                for key, value in keys:
                    found.setdefault(key, value)
        for key, value in self.editor_fallback:
            found.setdefault(key, value)
        return found

    def by_mask(self, file_name: str) -> str | None:
        """The lexer the first mask section matching *file_name* names (case ignored), or None."""
        name = file_name.lower()
        for masks, lexer in self.masks:
            if any(fnmatch.fnmatchcase(name, mask.lower()) for mask in masks):
                return lexer
        return None

    def by_shebang(self, first_line: str) -> str | None:
        """The lexer ``[#!]`` names for the interpreter on *first_line*'s shebang -- tried with its version number
        too, then without -- or None."""
        interpreter = shebang_interpreter(first_line)
        if interpreter is None:
            return None
        table = dict(self.shebangs)
        bare = re.sub(r"[\d.]+$", "", interpreter)
        return table.get(interpreter) or table.get(bare)


def parse_rules(text: str, source: str = "<string>") -> Rules:
    """*text* as :class:`Rules`, or ``ValueError`` saying where it is not an ``.ini``.

    A section is a mask with a ``lexer`` line, ``[#!]`` whose keys are
    interpreters (``;``-separated, as masks are), or ``[*]``.
    """
    parser = configparser.ConfigParser(
        interpolation=None, delimiters=("=",), comment_prefixes=("#", ";"),
        inline_comment_prefixes=None, empty_lines_in_values=False, default_section="\0",
    )
    parser.optionxform = str.lower  # type: ignore[assignment,method-assign]
    try:
        parser.read_string(text, source)
    except configparser.Error as error:
        raise ValueError(str(error)) from None
    masks, shebangs, fallback = [], [], AUTO
    editor: list[tuple[tuple[str, ...], tuple[tuple[str, Any], ...]]] = []
    editor_fallback: tuple[tuple[str, Any], ...] = ()
    for section in parser.sections():
        if section.strip() == "#!":
            for names, lexer in parser.items(section):
                shebangs.extend((name, lexer.strip().lower()) for name in patterns(names))
            continue
        keys = tuple(_editor_keys(parser.items(section)).items())
        lexer = parser.get(section, "lexer", fallback="").strip().lower()
        if section.strip() == "*":
            if lexer:
                fallback = NONE if lexer == NONE else AUTO
            editor_fallback = keys
            continue
        if keys:
            editor.append((tuple(patterns(section)), keys))
        if lexer:
            masks.append((tuple(patterns(section)), lexer))
    return Rules(tuple(masks), tuple(shebangs), fallback, tuple(editor), editor_fallback)


def editor_defaults_for(path: Any) -> dict[str, Any]:
    """``highlight.ini``'s editor keys for the file at *path*
    (:meth:`Rules.editor_defaults`).  Reads the rules: run it on a thread."""
    return read_rules().editor_defaults(os.path.basename(str(path)))


@lru_cache(maxsize=1)
def default_rules() -> Rules:
    """The template's own rules: what a missing ``highlight.ini`` means, so a
    file removed after the first start still colours as it did.  Parsed the
    first time a file is lexed, not at import: the template is long."""
    return parse_rules(TEMPLATES[HIGHLIGHT], HIGHLIGHT)

_rules_lock = threading.Lock()
_rules_cache: dict[str, tuple[tuple[int, int, int], Rules]] = {}


def read_rules() -> Rules:
    """``highlight.ini`` beside ``navigator.ini``, read again only once it has
    changed; the template's rules when it is missing or will not parse (a
    broken file is not worth failing to open the text over).  Touches the
    file system: run it on a thread."""
    path = path_of(HIGHLIGHT)
    revision = associations.layer_revision
    try:
        info = os.stat(path)
    except OSError:
        return _layered(default_rules())
    stamp = (info.st_mtime_ns, info.st_size, revision)
    with _rules_lock:
        cached = _rules_cache.get(str(path))
        if cached is not None and cached[0] == stamp:
            return cached[1]
    try:
        rules = parse_rules(path.read_text(encoding="utf-8", errors="replace"), str(path))
    except (OSError, ValueError):
        rules = default_rules()
    rules = _layered(rules)
    with _rules_lock:
        _rules_cache[str(path)] = (stamp, rules)
    return rules


def _layered(rules: Rules) -> Rules:
    """*rules* with the plugins' layers of ``highlight.ini`` after them: their
    sections are tried after every one of the file's, and ``[*]`` stays the file's."""
    from dataclasses import replace

    for source, text in associations.layer_texts(HIGHLIGHT):
        try:
            more = parse_rules(text, source)
        except ValueError as error:
            associations._report(error, source)
            continue
        rules = replace(rules, masks=rules.masks + more.masks, shebangs=rules.shebangs + more.shebangs,
                        editor=rules.editor + more.editor)
    return rules


def shebang_interpreter(first_line: str) -> str | None:
    """The interpreter a ``#!`` line runs, by its base name, or None.

    ``env`` is looked through, its options and ``NAME=value`` assignments
    skipped: ``#!/usr/bin/env -S python3.12 -u`` is ``python3.12``.
    """
    if not first_line.startswith("#!"):
        return None
    words = first_line[2:].split()
    if not words:
        return None
    name = os.path.basename(words[0])
    if name == "env":
        rest = [word for word in words[1:] if not word.startswith("-") and "=" not in word]
        if not rest:
            return None
        name = os.path.basename(rest[0])
    return name.lower() or None


@lru_cache(maxsize=None)
def _lexer_named(name: str) -> Any:
    """A lexer for the Pygments name or alias *name*, or None if there is none.

    Shared between threads: a lexer holds only its options, and every
    ``get_tokens_unprocessed`` call has its own generator.
    """
    from pygments.lexers import get_lexer_by_name
    from pygments.util import ClassNotFound

    from navigator.lib.highlight.lexers import NmlLexer, NssLexer

    # Navigator's own first: a checkout has no entry points to make them Pygments'.
    for own in (NmlLexer, NssLexer):
        if name in own.aliases:
            return own(stripnl=False, ensurenl=False)
    try:
        return _usable(get_lexer_by_name(name, stripnl=False, ensurenl=False))
    except ClassNotFound:
        return None


@lru_cache(maxsize=256)
def _lexer_guessed(file_name: str, head: str) -> Any:
    from pygments.lexers import find_lexer_class_for_filename

    try:
        cls = find_lexer_class_for_filename(file_name, head)
    except Exception:  # a lexer's analyse_text may choke on odd text
        return None
    return _usable(cls(stripnl=False, ensurenl=False)) if cls is not None else None


def _usable(lexer: Any) -> Any:
    """None for plain text, which has nothing to colour."""
    from pygments.lexers.special import TextLexer

    return None if isinstance(lexer, TextLexer) else lexer


def lexer_label(lexer: Any) -> str:
    """A lexer's short name, its first alias: ``python``, ``nml``."""
    aliases = getattr(lexer, "aliases", None) or ()
    return aliases[0] if aliases else str(getattr(lexer, "name", "")).lower()


def file_type_masks(file_type: str) -> tuple[str, ...]:
    """The file names the lexer chosen as *file_type* claims (``*.py``), none
    for :data:`NONE` or a name Pygments does not know."""
    return _masks_by_alias().get(file_type, ())


@lru_cache(maxsize=1)
def _masks_by_alias() -> dict[str, tuple[str, ...]]:
    """Every lexer's file names by each of its aliases, read from Pygments'
    table rather than the lexers, so that the *File type* menu's icons do not
    import fifty lexer modules."""
    from pygments.lexers import get_all_lexers

    from navigator.lib.highlight.lexers import NmlLexer, NssLexer

    masks = {alias: tuple(names) for _, aliases, names, _ in get_all_lexers(plugins=False)
             for alias in aliases}
    for own in (NmlLexer, NssLexer):
        masks.update((alias, tuple(own.filenames)) for alias in own.aliases)
    return masks


def file_type_label(file_type: str, lexer_name: str | None) -> str:
    """What the option strip says the text is coloured as: the type chosen from
    *File type*, else the lexer the thread found (*lexer_name*, "" for none),
    else -- nothing lexed yet -- ``auto``."""
    from navkit.i18n import tr

    if file_type == NONE:
        return tr("plain")
    if file_type:
        return file_type
    if lexer_name is None:
        return tr("auto")
    return lexer_name or tr("plain")


def lexer_for(file_name: str, first_line: str, rules: Rules | None = None,
              file_type: str = "") -> Any:
    """The lexer for the file called *file_name* whose first line is
    *first_line*, or None when it is not to be coloured.

    A *file_type* chosen from the *File type* menu decides alone: a lexer
    name, or :data:`NONE`.  Empty, the rules below do.

    The first ``highlight.ini`` mask that takes the name decides -- ``auto``
    there being Pygments' own guess from the name and the first line; then
    ``[#!]`` by the interpreter on the first line; then, unless ``[*]`` says
    ``none``, Pygments' guess.  A lexer name Pygments does
    not know counts as no answer at that step.  *rules* default to
    :func:`read_rules`' -- on a thread, then.
    """
    if file_type:
        return None if file_type == NONE else _lexer_named(file_type)
    if rules is None:
        rules = read_rules()
    name = os.path.basename(file_name)
    for chosen in (rules.by_mask(name), rules.by_shebang(first_line)):
        if chosen == NONE:
            return None
        if chosen == AUTO:
            # A mask that names several languages: Pygments tells them apart.
            return _lexer_guessed(name, first_line)
        if chosen is not None:
            lexer = _lexer_named(chosen)
            if lexer is not None:
                return lexer
    if rules.fallback == NONE:
        return None
    return _lexer_guessed(name, first_line)


@lru_cache(maxsize=None)
def classes_of(token_type: Sequence[str]) -> tuple[str, ...]:
    """The part classes a token of *token_type* is painted with: its type's
    pieces lower-cased, ``Literal.String.Double`` giving ``literal``, ``string``
    and ``double``.  Text, whitespace, errors and the bare root give none --
    plain text, no span."""
    pieces = tuple(piece.lower() for piece in token_type)
    if not pieces or pieces[0] in ("text", "whitespace", "error", "other"):
        return ()
    return pieces


def lex_lines(lexer: Any, lines: Sequence[str], until_line: int,
              stop: threading.Event | None = None) -> list[list[Span]] | None:
    """The spans of each of *lines*, from the first through *until_line* (or
    the last, if fewer), lexed as one text joined with line breaks.

    Spans are string indices within their line; a token running over a break
    is cut at it.  Lines past *until_line* are not lexed at all, which is
    what keeps typing near the top of a long file cheap.  None if *stop* was
    set meanwhile.
    """
    last = min(until_line, len(lines) - 1)
    spans: list[list[Span]] = [[] for _ in range(last + 1)]
    if last < 0:
        return spans
    text = "\n".join(lines)
    number, start = 0, 0
    end_of_line = len(lines[0])
    for index, token_type, value in lexer.get_tokens_unprocessed(text):
        if stop is not None and stop.is_set():
            return None
        classes = classes_of(token_type)
        position, finish = index, index + len(value)
        while position < finish:
            while position > end_of_line:
                number += 1
                if number > last:
                    return spans
                start = end_of_line + 1
                end_of_line = start + len(lines[number])
            if position == end_of_line:
                # The break itself belongs to no line.
                position += 1
                continue
            cut = min(finish, end_of_line)
            if classes:
                spans[number].append((position - start, cut - start, classes))
            position = cut
    return spans


def lex_text(name: str, lines: Sequence[str]) -> list[list[Span]]:
    """Every one of *lines* lexed by the Pygments lexer *name*, at once and
    on the caller's thread -- for a few lines already in memory, such as a
    traceback; a file goes through :func:`lex_lines` on a thread.  No spans at
    all (one empty list a line) when there is no such lexer or it fails."""
    plain: list[list[Span]] = [[] for _ in lines]
    lexer = _lexer_named(name)
    if lexer is None or not lines:
        return plain
    try:
        # With a line break after the last line too, as a file ends: a lexer
        # whose rules each end in one (`pytb') leaves a last line without it
        # plain.  The empty line it makes is not one of *lines*.
        return (lex_lines(lexer, [*lines, ""], len(lines)) or [*plain, []])[:-1]
    except Exception:  # a lexer that chokes on this text: plain
        return plain


def lex_bytes(lexer: Any, data: bytes, base: int, codec: str = "utf-8",
              stop: threading.Event | None = None) -> list[Span] | None:
    """The coloured spans of *data*, which starts at byte *base* of the file,
    in byte offsets; only those with classes, in order.  None if *stop* was
    set meanwhile.

    *codec* is the viewer's encoding: UTF-8 with undecodable bytes kept as
    themselves, or a one-byte code page, where a character is a byte.
    """
    one_byte = codec != "utf-8" or data.isascii()
    if codec == "utf-8":
        text = data.decode("utf-8", errors="surrogateescape")
    else:
        text = data.decode(codec, errors="replace")
    spans: list[Span] = []
    at = base
    for _, token_type, value in lexer.get_tokens_unprocessed(text):
        if stop is not None and stop.is_set():
            return None
        size = len(value) if one_byte else len(value.encode("utf-8", errors="surrogateescape"))
        classes = classes_of(token_type)
        if classes and size:
            spans.append((at, at + size, classes))
        at += size
    return spans


def shift_spans(spans: list[list[Span]], kind: str, start: Any, end: Any) -> None:
    """Move per-line *spans* in place with an edit, so colours stay on their
    text until it is lexed again.

    *kind*, *start* and *end* are ``EditBuffer``'s report: ``insert`` put text
    from *start* to *end*, ``delete`` took out what lay between them.  Text
    typed inside a span widens it, so typing in a comment stays a comment.
    """
    line, index = start.line, start.index
    if line >= len(spans):
        return
    if kind == "insert":
        width = end.index - index
        before, after = [], []
        for first, last, classes in spans[line]:
            if last <= index:
                before.append((first, last, classes))
            elif first >= index:
                after.append((first, last, classes))
            elif end.line == line:
                before.append((first, last + width, classes))
            else:
                before.append((first, index, classes))
                after.append((index, last, classes))
        moved = [(first - index + end.index, last - index + end.index, classes)
                 for first, last, classes in after]
        if end.line == line:
            spans[line] = before + moved
            return
        spans[line] = before
        spans[line + 1:line + 1] = [[] for _ in range(end.line - line - 1)] + [moved]
        return
    if end.line == line:
        width = end.index - index

        def place(at: int) -> int:
            return at if at <= index else index if at <= end.index else at - width

        spans[line] = [(place(first), place(last), classes) for first, last, classes in spans[line]
                       if place(last) > place(first)]
        return
    kept = [(first, min(last, index), classes) for first, last, classes in spans[line]
            if first < index]
    if end.line < len(spans):
        tail = [(max(first, end.index) - end.index + index, last - end.index + index, classes)
                for first, last, classes in spans[end.line] if last > end.index]
    else:
        tail = []
    spans[line] = kept + tail
    del spans[line + 1:end.line + 1]
