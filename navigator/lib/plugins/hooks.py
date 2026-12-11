"""Every hook Navigator fires, declared once (``navkit.hooks``).

A plugin subscribes by these names -- ``host.on("file.copy", fn, phase="before")``
-- and the modules that fire them import this one, so a name exists whenever
its caller does.  A ``before`` phase (``veto=True``) is asked ahead of the
work and may refuse it or change the payload; an ``after`` phase is told once
it is done.  Navml's own are in :mod:`navml.hooks`.

The payloads are what the keywords say: a source is a ``Path`` on the disk or a
:class:`~navigator.lib.drives.Location` on another drive.  **Handlers run on the
event loop**, whatever thread the work was on.  A keyword a phase does not use
(``done`` in ``before``) is left out of that phase's payload: read it with
``call.get``.
"""

from __future__ import annotations

import navml.hooks  # noqa: F401 -- window.opened, window.closed
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from navkit.hooks import declare

#: Every ``file.*`` hook's ``after`` says whether it was Undo (Ctrl+Z) taking
#: something back: an Undo is never asked first -- it takes back what was
#: allowed -- but an observer (a sync, an index) has to hear of it.
_UNDO = "``after`` only: True when this was Undo taking an earlier operation back (Undo is never asked ``before``)"

for _name, _what in (("file.copy", "copied"), ("file.move", "moved, renamed to another directory, or restored from the Trash")):
    declare(
        _name,
        f"Files are about to be {_what} (``before``, may refuse) / were (``after``).  "
        "Asked once the dialog was answered, so the sources and target are the user's final ones.",
        veto=True,
        sources="the sources, a list of Path or Location (a ``before`` handler may change the list, unless *pairs* is given)",
        target="the destination as the user wrote it, a string (may be changed); '' when *pairs* says where each goes",
        pairs="``[(source, destination)]`` when each source has its own destination (Synchronize, Undo, Restore "
              "from Trash), else None; cannot be changed",
        panel="the Panel the work was started from, or None",
        done="``after`` only: the sources copied or moved in full",
        stopped="``after`` only: True when the user stopped it",
        undo=_UNDO,
    )

declare(
    "file.erase",
    "Files are about to be erased or sent to the Trash (``before``, may refuse) / were (``after``).",
    veto=True,
    sources="the paths to erase, a list of Path or Location (a ``before`` handler may change the list)",
    trash="True when they go to the freedesktop Trash",
    done="``after`` only: the sources erased in full",
    undo=_UNDO,
)
declare(
    "file.mkdir",
    "A directory is about to be made (``before``, may refuse) / was (``after``).",
    veto=True,
    base="the Location it is made in",
    name="the name asked for, possibly a path of several directories (may be changed)",
    made="``after`` only: every directory made on the way, outermost first (a list of Locations; empty when it was there)",
)
declare(
    "file.rename",
    "Files are about to be renamed in place (``before``, may refuse) / were (``after``): F6 on one file and Alt+A.",
    veto=True,
    pairs="list of ``(Location of the directory, old name, new name)``: what is asked in ``before`` (a handler may change the list) and what was renamed in ``after``",
    undo=_UNDO,
)
declare(
    "file.link",
    "Links are about to be made to files (``before``, may refuse) / were (``after``): Shift+F5, and a drop's *Link*.",
    veto=True,
    sources="what the links point at, a list of Path or Location (a ``before`` handler may change the list)",
    target="where the links go, as the user wrote it (may be changed)",
    hard="True for hard links, False for symbolic ones",
    panel="the Panel the work was started from",
    done="``after`` only: the sources linked",
)
declare(
    "file.attributes",
    "Files' attributes are about to be changed (``before``, may refuse) / were (``after``): Alt+E -- mode, "
    "owner, times, ACL entries, extended attributes, flags.",
    veto=True,
    sources="the files, a list of Path or Location",
    request="the ``navigator.lib.file_ops.fileattr.AttrRequest`` the dialog answered (what is to change)",
    done="``after`` only: the files changed without a failure",
)
declare(
    "file.write",
    "Navigator is about to write a file (``before``, may refuse) / wrote it (``after``): the editor's save, "
    "Save as and ^K W, the viewer's hex-edit store and Save as, UU encode and decode, split and combine, "
    "encrypt and decrypt, text conversion (each file rewritten in place) and checksum files.  Asked once "
    "for each file, before the first byte of any of them: a refusal stops the whole operation, nothing "
    "written.  Not the operations above, which have their own hooks.",
    veto=True,
    path="the Path (or Location, on another drive) written",
    exists="True when it is there already, so the write replaces it (None in an operation's ``after``)",
    origin="what writes it: ``editor``, ``editor block`` (^K W), ``viewer``, ``uu encode``, ``uu decode``, "
           "``split``, ``combine``, ``encrypt``, ``decrypt``, ``text conversion`` or ``checksum``",
)
declare(
    "file.saved",
    "A file Navigator wrote -- the editor's save, a rename, a list or a checksum file -- is on the disk.",
    path="the Path",
)
declare(
    "job.finished",
    "A background-capable job (copy, move, erase, rename) ended: its progress box is gone.",
    title="the job's caption (``Copy``, ``Erase``...), or ''",
    subject="what it was working on, one line, or ''",
    stopped="True when the user stopped it",
    failed="True when it ended with an error",
)
declare(
    "panel.directory_changed",
    "A panel came to a directory and its listing is in (not a re-read of the same one).",
    panel="the Panel",
    location="the Location now listed",
    previous="the Location listed before, or None",
    error="the reason the directory could not be read, or None",
)
declare(
    "panel.selection_changed",
    "The set of tagged entries of a panel changed (once per batch of events).",
    panel="the Panel",
    marked="frozenset of the tagged entries' keys",
)
declare(
    "settings.saved",
    "A section of ``navigator.ini`` was written by a setup dialog or a window that keeps its choices.",
    section="the section's name, or None for the whole file",
)
declare(
    "editor.opened",
    "A text was taken up in the editor on the desktop -- read from a file, or new -- by its first view.",
    editor="the FileEditor",
    path="the text's Path, or None for one never saved",
)
declare(
    "editor.closed",
    "The last view of an editor's text left it: the window closed, or another text taken up in its place.",
    editor="the FileEditor that left it last",
    path="the text's Path, or None",
)
declare(
    "history.cleared",
    "Startup's *Clear History* emptied Navigator's histories at the start, what is pinned kept: a plugin "
    "empties its own lists of the same kind (the projects plugin's projects opened) the same way.",
    lists="the names of Navigator's own lists emptied: ``inputs``, ``viewed``, ``edited``",
)
declare(
    "drive.connected",
    "A connection to another drive was opened (SFTP, FTP, S3, a container...).",
    site="the Site",
)
declare(
    "drive.lost",
    "A connection to another drive ended: closed by the user, idle, or lost.",
    site="the Site",
    why="``closed`` or ``lost``",
)


def refusal_text(call: Any) -> str:
    """What is said of a vetoed ``before`` (*call*): the plugin's reason, or,
    when it gave none, its name (else the hook's) -- a refusal is never
    silent.  The plugin's own text and names, so nothing to translate here."""
    return call.reason or call.by or call.name


async def ask_write(path: Any, origin: str, *, exists: bool | None = None) -> Any:
    """``file.write``, before: the plugins asked whether *path* may be written
    by *origin* (``editor``, ``editor block``, ``viewer``); the ``Call``, whose
    ``vetoed`` the caller reads.  *exists* is looked up, on a thread, unless
    given (a place on another drive: given)."""
    import asyncio
    import os

    from navkit.hooks import HOOKS

    if not HOOKS.has("file.write", "before"):
        from navkit.hooks import Call

        return Call("file.write", "before", {"path": path, "exists": exists, "origin": origin})
    if exists is None:
        exists = await asyncio.to_thread(os.path.lexists, path)
    return await HOOKS.before("file.write", path=path, exists=exists, origin=origin)


def told_written(path: Any, origin: str, exists: bool | None) -> None:
    """``file.write``, after: *path* written by *origin*."""
    from navkit.hooks import HOOKS

    HOOKS.fire("file.write", path=path, exists=exists, origin=origin)


# -- asking from a worker thread -------------------------------------------------------------------


class WriteRefused(ValueError):
    """A plugin refused a ``file.write``: what a worker raises, before it has
    written anything.  A ``ValueError``, which the operations already say in
    an error box; its text is the refusal (:func:`refusal_text`)."""


@dataclass(frozen=True)
class WriteAsked:
    """The question a worker puts (``Job.ask``) before it writes *paths*:
    whether the plugins let it.  The loop answers with :func:`answer_write`."""

    paths: tuple[Any, ...]
    exists: tuple[bool, ...]
    origin: str


def asker(job: Any, origin: str) -> Callable[[list[Any], list[bool]], None] | None:
    """What a worker calls -- ``ask(paths, exists)``, on its thread -- before
    writing *paths*: it puts a :class:`WriteAsked` to the loop through *job* and
    raises :class:`WriteRefused` when a plugin said no.  None when no plugin
    listens to ``file.write`` (nothing to ask, and no round trip)."""
    from navkit.hooks import HOOKS

    if not HOOKS.has("file.write", "before"):
        return None

    def ask(paths: list[Any], exists: list[bool]) -> None:
        if not paths:
            return
        answer = job.ask(WriteAsked(tuple(paths), tuple(exists), origin))
        if answer:
            raise WriteRefused(answer)

    return ask


async def answer_write(question: WriteAsked) -> str:
    """The loop's answer to a :class:`WriteAsked`: ``file.write`` asked for each
    path in turn; ``""`` when all may be written, else the first refusal's text."""
    return await ask_writes(list(zip(question.paths, question.exists)), question.origin)


async def ask_writes(targets: list[tuple[Any, bool]], origin: str) -> str:
    """``file.write`` asked for each ``(path, exists)`` of *targets* (on the
    loop); ``""`` when all may be written, else the first refusal's text."""
    from navkit.hooks import HOOKS

    if not HOOKS.has("file.write", "before"):
        return ""
    for path, exists in targets:
        call = await HOOKS.before("file.write", path=path, exists=exists, origin=origin)
        if call.vetoed:
            return refusal_text(call)
    return ""


def told_writes(paths: list[Any], origin: str) -> None:
    """``file.write``, after, for each of *paths* an operation wrote."""
    from navkit.hooks import HOOKS

    for path in paths:
        HOOKS.fire("file.write", path=path, exists=None, origin=origin)
