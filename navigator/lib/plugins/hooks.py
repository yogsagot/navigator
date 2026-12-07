"""Every hook Navigator fires, declared once (``navkit.hooks``).

A plugin subscribes by these names -- ``host.on("file.copy", fn, phase="before")``
-- and the modules that fire them import this one, so a name exists whenever
its caller does.  A ``before`` phase (``veto=True``) is asked ahead of the
work and may refuse it or change the payload; an ``after`` phase is told once
it is done.  Navml's own are in :mod:`navml.hooks`.

The payloads are what the keywords say: a source is a ``Path`` on the disk or a
:class:`~navigator.lib.drives.Location` on another drive.  **Handlers run on the event loop**, whatever thread the work was
on.
"""

from __future__ import annotations

import navml.hooks  # noqa: F401 -- window.opened, window.closed
from navkit.hooks import declare

for _name, _what in (("file.copy", "copied"), ("file.move", "moved or renamed to another directory")):
    declare(
        _name,
        f"Files are about to be {_what} (``before``, may refuse) / were (``after``).  "
        "Asked once the dialog was answered, so the sources and target are the user's final ones.",
        veto=True,
        sources="the sources, a list of Path or Location (a ``before`` handler may change the list; a Synchronize run lists its pairs' sources and cannot)",
        target="the destination as the user wrote it, a string (may be changed)",
        panel="the Panel the work was started from, or None",
        done="``after`` only: the sources copied or moved in full",
        stopped="``after`` only: True when the user stopped it",
    )

declare(
    "file.erase",
    "Files are about to be erased or sent to the Trash (``before``, may refuse) / were (``after``).",
    veto=True,
    sources="the paths to erase, a list of Path or Location (a ``before`` handler may change the list)",
    trash="True when they go to the freedesktop Trash",
    done="``after`` only: the sources erased in full",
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
