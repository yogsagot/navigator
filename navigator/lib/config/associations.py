"""What runs for a file or a key: DOS Navigator's ``DN.EXT``, ``DN.VWR``,
``DN.EDT`` and ``DN.XRN``, as ``.ini`` files.

DN kept four text files of its own formats beside DN.EXE, each telling it
what to run: ``DN.EXT`` for Enter on a file by its extension (``ExecFile``),
``DN.VWR`` and ``DN.EDT`` for the viewer and editor a file's extension wants
(``ExecExtFile``), and ``DN.XRN`` for Ctrl+Shift+F1 .. F10's *Quick run*
(``QuickExecExternal``).  Here they are one format -- a departure, by
request: an ``.ini`` file each, beside ``navigator.ini``:

- :data:`EXTENSIONS` (``extensions.ini``), :data:`VIEWERS` (``viewers.ini``)
  and :data:`EDITORS` (``editors.ini``): a section is a mask, the panel's own
  ``;``-separated shell patterns (``[*.tar.gz;*.tgz]``), matched without
  regard to case as DN's extensions were.  The first section that matches
  wins.
- :data:`QUICK_RUN` (``quickrun.ini``): a section is a key, ``[F1]`` ..
  ``[F10]``.

In a section every key is a caption and its value what runs: one line or
several, indented under the first, in the user menu's language --
``!.!`` the file, ``!\\`` its directory, ``%1`` the tagged list, ``<Title``
and ``<=text`` and ``%3`` .. ``%9`` asking for parameters
(:mod:`navigator.lib.config.usermenu`).  A section with one entry runs it; one with
several offers them in a menu, as DN's Alt+Enter offered ``DN.EXT``'s
``[ ]`` menu -- Navigator keeps Alt+Enter for *Insert name*, so the menu is
what several entries mean rather than a key of its own, and DN's
Shift+Enter variant (``( )``) has no key and so no place.  Enter on a file
``extensions.ini`` has nothing for opens it in the desktop's application,
where DN did nothing -- a departure, *Pass other files to desktop* in File
Manager Setup (``Shell.open_on_desktop``, :mod:`navigator.lib.system.gio`).

A fifth, :data:`HIGHLIGHT` (``highlight.ini``, DN's ``DN.HGL``), lives
beside them and is seeded with them, but says which lexer colours a file
rather than what runs: :mod:`navigator.lib.highlight` reads it.  A sixth,
:data:`MENU` (``menu.ini``), is F2's user menu, read by
:mod:`navigator.lib.config.usermenu`; it is only seeded here.

The files are only ever read whole, on a thread: :func:`read`.  Each is
written from its template the first time Navigator starts without it
(:func:`seed_all`), as DN's came filled in.
"""

from __future__ import annotations

import configparser
import fnmatch
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import TYPE_CHECKING

from navigator.lib.appearance.filetypes import patterns
from navigator.settings import config_dir

if TYPE_CHECKING:
    from navigator.lib.config.usermenu import Commands

#: Enter on a file that is not to be run itself: DN's ``DN.EXT``.
EXTENSIONS = "extensions.ini"
#: The viewer a file wants: DN's ``DN.VWR``.
VIEWERS = "viewers.ini"
#: The editor a file wants: DN's ``DN.EDT``.
EDITORS = "editors.ini"
#: Ctrl+Shift+F1 .. F10: DN's ``DN.XRN``.
QUICK_RUN = "quickrun.ini"
#: Which lexer colours which file: DN's ``DN.HGL``.  Its own format, read by
#: :mod:`navigator.lib.highlight`; only its place and template are kept here.
HIGHLIGHT = "highlight.ini"
#: The editor's macros (DN's ``MACRO`` blocks in ``DN.HGL``): ``navigator.lib.config.macros``.
MACROS = "macros.ini"
#: F2's user menu, DN's ``DN.MNU``: :mod:`navigator.lib.config.usermenu` reads it.
MENU = "menu.ini"  # usermenu.GLOBAL_NAME, spelt out: importing the user menu is for when it is used


@dataclass(frozen=True)
class Action:
    """One entry of a section: its caption, and what it runs."""

    caption: str
    commands: Commands


@dataclass(frozen=True)
class Group:
    """One section: its name -- a mask, or a key -- and its entries in order."""

    name: str
    actions: tuple[Action, ...]

    def matches(self, file_name: str) -> bool:
        """Whether *file_name* is one of this section's, case aside."""
        name = file_name.lower()
        return any(fnmatch.fnmatchcase(name, pattern.lower()) for pattern in patterns(self.name))


#: What plugins add under each file's own sections, by file name: ``(owner,
#: source)``, a ``Path`` read when the file is or the text itself.  **After**
#: the user's, so the first match -- the user's -- wins and a plugin only
#: fills in what the file leaves open.
LAYERS: dict[str, list[tuple[str, str | Path]]] = {}

#: Bumped by every change to :data:`LAYERS`: what a reader that caches by the
#: file's stamp adds to it (``highlight.read_rules``, the lsp plugin's ``config.read``).
layer_revision = 0

#: What can be layered: the files read by :func:`read`, and the two with a reader of their own.
LAYERABLE = ()  # set below, once the names are all there


def add_layer(file_name: str, source: str | Path, owner: str = "") -> None:
    """Sections for *file_name* (``extensions.ini``, ``viewers.ini``,
    ``editors.ini``, ``quickrun.ini``, ``highlight.ini``, ``macros.ini``, or a
    plugin's own registered with *layerable* -- ``lsp.ini``), as
    that file spells them -- *source* its text or a ``Path`` to it -- read
    after the user's own.  A layer that does not parse is left out and
    reported.  ``ValueError`` for another file.  Taken back by :func:`remove_layers`."""
    global layer_revision
    if file_name not in LAYERABLE:
        raise ValueError(f"{file_name} takes no layers; {', '.join(LAYERABLE)} do")
    LAYERS.setdefault(file_name, []).append((owner, source))
    layer_revision += 1


def remove_layers(owner: str) -> int:
    """Every layer *owner* added, gone; how many."""
    global layer_revision
    gone = 0
    for name in list(LAYERS):
        kept = [layer for layer in LAYERS[name] if layer[0] != owner]
        gone += len(LAYERS[name]) - len(kept)
        if kept:
            LAYERS[name] = kept
        else:
            del LAYERS[name]
    if gone:
        layer_revision += 1
    return gone


def layer_texts(file_name: str) -> list[tuple[str, str]]:
    """*file_name*'s layers as ``(source name, text)``, in the order added; one
    that cannot be read is reported and left out.  Touches the disk: on a thread."""
    found: list[tuple[str, str]] = []
    for owner, source in list(LAYERS.get(file_name, ())):
        name = f"{owner or 'plugin'}:{file_name}"
        if isinstance(source, Path):
            try:
                found.append((str(source), source.read_text(encoding="utf-8", errors="replace")))
            except OSError as error:
                _report(error, name)
        else:
            found.append((name, source))
    return found


def _report(error: BaseException, name: str) -> None:
    from navkit.hooks import HOOKS

    HOOKS.report(error, f"layer {name}")


def path_of(file_name: str) -> Path:
    """Where *file_name* (one of :data:`TEMPLATES`') lives: beside ``navigator.ini``."""
    return config_dir() / file_name


def parse(text: str, source: str = "<string>") -> list[Group]:
    """*text* as sections, or ``ValueError`` saying where it is not an ``.ini``.

    Captions keep their case, ``=`` alone separates a caption from its
    commands (a ``:`` belongs to the shell), and nothing on a line is a
    comment -- ``;`` and ``#`` are the shell's there -- but a line that
    starts with either.
    """
    parser = configparser.ConfigParser(
        interpolation=None, delimiters=("=",), comment_prefixes=("#", ";"),
        inline_comment_prefixes=None, empty_lines_in_values=False, default_section="\0",
    )
    parser.optionxform = str  # type: ignore[assignment,method-assign]
    try:
        parser.read_string(text, source)
    except configparser.Error as error:
        raise ValueError(str(error)) from None
    from navigator.lib.config.usermenu import commands_of

    return [
        Group(name, tuple(Action(caption, commands_of(value.splitlines()))
                          for caption, value in parser.items(name)))
        for name in parser.sections()
    ]


def read(file_name: str) -> list[Group]:
    """The sections of *file_name* (one of the four); none when it is missing.

    Touches the file system: run it on a thread.  ``OSError`` for a file that
    is there and will not read, ``ValueError`` for one that is not an ``.ini``.
    """
    path = path_of(file_name)
    try:
        groups = parse(path.read_text(encoding="utf-8", errors="replace"), str(path))
    except FileNotFoundError:
        groups = []
    # The plugins', under the user's: the first match is the user's.
    for source, text in layer_texts(file_name):
        try:
            groups.extend(parse(text, source))
        except ValueError as error:
            _report(error, source)
    return groups


def for_file(groups: list[Group], file_name: str) -> Group | None:
    """The first section whose mask takes *file_name*, or None."""
    return next((group for group in groups if group.actions and group.matches(file_name)), None)


def for_key(groups: list[Group], key: str) -> Group | None:
    """The section named *key* (``F1``, any case), or None."""
    return next((group for group in groups if group.actions and group.name.lower() == key.lower()), None)


#: What the files hold when Options opens one that is not there yet:
#: the format, and an example to change -- DN shipped its files filled in.
TEMPLATES = {
    EXTENSIONS: """\
# Enter on a file that is not itself a program: what runs, by the file's name.
# Options > Extension file edit.  A section is a mask (`;'-separated patterns,
# case aside); the first that matches wins.  Each line below it is
# `Caption = commands': one entry runs at once, several are offered in a menu.
# Commands may go on over indented lines, in the user menu's language: !.! is
# the file, !\\ its directory, %1 a file listing the tagged names, and <Title,
# <=default or %3..%9 ask for parameters first.

[*.tar;*.tar.gz;*.tgz;*.tar.bz2;*.tar.xz]
List = tar tvf !.!
Extract here = tar xvf !.!

[*.py]
Run = python3 !.!
""",
    VIEWERS: """\
# The viewer a file wants: what F3 runs for it before the internal viewer --
# after a database or spreadsheet file and an archive, which open in their
# own windows and in the panel -- and in place of $PAGER with System Setup's
# Internal viewer off.  Alt+F3 (Alternate view) always opens the internal
# viewer.  A file no section takes is viewed as before.  Options > Viewers.
# The format is extensions.ini's: a mask, then `Caption = commands', several
# offered in a menu; !.! is the file.  For example:
#
# [*.pdf]
# PDF viewer = xdg-open !.!
""",
    EDITORS: """\
# The editor a file wants: what F4 runs with System Setup's Internal editor
# off, and Alt+F4 (Alternate edit) with it on.  A file no section takes is
# edited as before -- Alt+F4 then offers the console editors installed.
# Options > Editors.  The format is extensions.ini's: a mask, then
# `Caption = commands', several offered in a menu; !.! is the file.  A command
# starting & runs in a window of its own: Vim = &vim !.!  -- and a line <& close
# before it closes the window as soon as the editor quits.

[*.odt;*.docx]
Word processor = libreoffice !.!
""",
    QUICK_RUN: """\
# Quick run: Ctrl+Shift+F1 .. F10 run their section, [F1] .. [F10], from the
# panels.  Options > Quick run file edit.  Each line is `Caption = commands':
# one runs at once, several are offered in a menu.  The user menu's macros
# work here: !.! is the file at the cursor, <Title asks for parameters.

[F1]
Disk usage = du -sh !\\*
""",
    # Every language Pygments knows, written out by tools/highlight_ini.py.
    HIGHLIGHT: files("navigator.assets").joinpath("highlight.ini").read_text(encoding="utf-8"),
    # A user menu for a Linux desktop, to change or replace.
    MENU: files("navigator.assets").joinpath("menu.ini").read_text(encoding="utf-8"),
    # The editor's macros, commented and with a few to start from.
    MACROS: files("navigator.assets").joinpath("macros.ini").read_text(encoding="utf-8"),
}


def seed(file_name: str) -> bool:
    """Write *file_name* (one of :data:`TEMPLATES`') from its template if it is not there.

    True when it was written, False when it was there already; ``OSError``
    when it could not be.  Never overwrites: the file is created exclusively.
    """
    path = path_of(file_name)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as stream:
            stream.write(TEMPLATES[file_name])
    except FileExistsError:
        return False
    return True


def seed_all() -> list[str]:
    """Each of :data:`TEMPLATES`' files that is missing written from its template, as
    ``navigator.ini`` is written with its defaults at the first start.

    A complaint for each that could not be, rather than an exception: a file
    that cannot be written only leaves its association empty.
    """
    problems = []
    for file_name in TEMPLATES:
        try:
            seed(file_name)
        except OSError as error:
            problems.append(f"{path_of(file_name)}: {error.strerror or error}")
    return problems


LAYERABLE = (EXTENSIONS, VIEWERS, EDITORS, QUICK_RUN, HIGHLIGHT, MACROS)


def register_file(file_name: str, template: str, *, layerable: bool = True) -> None:
    """A plugin's own file beside ``navigator.ini`` (``lsp.ini``, the language
    server plugin's): written from *template* if it is not there -- at once,
    and by :func:`seed` whenever it is edited -- and, *layerable*, taking
    other plugins' layers (:func:`add_layer`).  Its reader is the plugin's:
    :func:`path_of`, :func:`layer_texts`, :data:`layer_revision`.
    ``ValueError`` for a name Navigator's own files have.  Taken back by
    :func:`unregister_file`; the file stays, the user's."""
    global LAYERABLE
    if file_name in TEMPLATES or file_name in LAYERABLE or "/" in file_name or not file_name.endswith(".ini"):
        raise ValueError(f"{file_name} is not a name a plugin's file can have here")
    TEMPLATES[file_name] = template
    if layerable:
        LAYERABLE = (*LAYERABLE, file_name)


def unregister_file(file_name: str) -> None:
    """A :func:`register_file` taken back: no template, no layers."""
    global LAYERABLE
    TEMPLATES.pop(file_name, None)
    LAYERABLE = tuple(name for name in LAYERABLE if name != file_name)
    LAYERS.pop(file_name, None)
