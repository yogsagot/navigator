"""Copying and moving files: DOS Navigator's ``FILECOPY.PAS``.

The model half of F5 and F6, with no widget in it.  :func:`run` is the worker
the file manager starts on a thread; everything it needs to tell the user or
ask of them goes through a :class:`CopyJob`, which is the only thing the
thread and the loop share -- :class:`navigator.lib.system.job.Job`'s *Stop*, pause and
one question at a time, and the progress fields the worker writes and the
loop reads.  Nothing reactive crosses, which is the loop's alone
(``viewer.SearchJob`` is the same shape, smaller).

What is DN's and what is not:

* **The five copy modes are DN's** (``cpmOverwrite`` ... ``cpmRefresh``), in
  its order, so a mode is the radio button's index.  *Ask* puts DN's
  *Confirm* query, whose Overwrite, Append and Skip can be made to stand for
  every file after it, and whose Rename never can.
* **The option bits keep DN's positions**, so *Remove source* is still
  ``$08``; the two DOS-isms beside it are Linux's own options instead --
  *Preserve attributes* where *Verify disk writes* was, *Follow symlinks*
  where *Copy descriptions* was.
* **A move renames first**, as DN's ``DoRename`` did on one drive, and falls
  back to copying and deleting when the kernel says ``EXDEV``.
* **The target is read as DN read it**: an existing directory, or a name
  ending in ``/``, is where the files go; a name with ``*`` or ``?`` in it is
  a mask each name is renamed by (DN's ``MkName``); anything else is the new
  name of a single file.  For several, a plain name not there is **a
  directory to create** -- a departure: DN made it the mask (``Mask :=
  Nm+Xt``), so every file went to that one name and all but the last were
  lost.  ``TEMP:``, ``LINK:``, archives and DOS devices are not ported.
"""

from __future__ import annotations

import errno
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO, Any, Callable

from navkit.i18n import tr

from navigator.lib.drives import Location, drive_of
from navigator.lib.drives.base import UNSUPPORTED
from navigator.lib.drives.location import shown  # noqa: F401 -- re-exported
from navigator.lib.file_ops import uncopy
from navigator.lib.system.job import POLL, Job, Stopped

#: The copy modes, which are the dialog's radio buttons in order.
OVERWRITE, APPEND, ASK, SKIP, REFRESH = range(5)

#: The option bits, which are the dialog's check boxes in order.
CHECK_FREE = 0x01
PRESERVE = 0x02
FOLLOW_LINKS = 0x04
MOVE = 0x08

#: How much is read and written at a time.
CHUNK = 1 << 20

@dataclass
class CopyRequest:
    """What the Copy dialog answered."""

    sources: list[Path | Location]
    target: str
    mode: int = ASK
    options: int = PRESERVE
    #: System Setup's *Flush buffers*: each file written is synced to disk
    #: before it counts as copied -- and before a move deletes its source.
    #: A departure: DN flushed once, at the end, after the sources had gone.
    flush: bool = False
    #: *Extract* without path names (``dlgExtract``'s box unticked): every
    #: file under a directory copied goes into the target itself, no
    #: directory made for it.
    flatten: bool = False
    #: Each source with its own target, ``(source, target)``, in place of
    #: *sources* and *target*: the target is the very path the source is
    #: copied to, and its directory is there, or in *directories*.
    #: Navigator's own, for *Synchronize* (:mod:`navigator.lib.file_ops.dirsync`),
    #: whose copies go both ways in one job.
    pairs: list[tuple[Path | Location, Path | Location]] | None = None
    #: With *pairs*: directories made first, and any missing above them --
    #: where a file mask has *Synchronize* copy files out of a directory the
    #: other side lacks, rather than the directory whole.
    directories: list[Path | Location] | None = None
    #: File > Archive > *Create archive...*'s: how the new archive the target names is
    #: packed (``archive.ArchiveOptions``); None packs as an F5 into one does.
    archive: Any = None
    #: The sources are a *Find:* listing's, from many directories (DN's
    #: ``cpoFromTemp``): a move to a mask with no directory renames each
    #: where it is (:func:`in_place_name`).
    from_listing: bool = False

    @property
    def move(self) -> bool:
        """Whether this is a move (F6) rather than a copy."""
        return bool(self.options & MOVE)


# -- the questions -------------------------------------------------------------


@dataclass
class Overwrite:
    """DN's ``dlgOverwriteQuery``: *dest* is there already.

    Answered with an :class:`OverwriteAnswer`, or ``None`` for Cancel.
    """

    source: Path | Location
    dest: Path | Location
    source_size: int
    source_mtime: float
    dest_size: int
    dest_mtime: float


@dataclass
class OverwriteAnswer:
    """What the user answered the overwrite query (:class:`OverwriteQuery`)."""

    #: ``"overwrite"``, ``"append"``, ``"rename"`` or ``"skip"``.
    action: str
    #: *Accept choice for all files*; ignored for a rename, as DN ignored it.
    all: bool = False
    #: The new name, for a rename.
    name: str = ""


@dataclass
class NoRoom:
    """``erNotDiskSpace1``: *Copy other files?*  True skips this one, False stops."""

    dest: Path | Location
    size: int
    free: int
    #: Where the target's file system is: DN's drive letter, here the
    #: mount point (or the server, for a remote drive).
    drive: str = ""


#: The answer to a :class:`Failure` that may be tried as root: do the step
#: again through :data:`~navigator.lib.drives.root.ROOT_DRIVE` (a departure;
#: ``navigator.lib.system.elevate``).
AS_ROOT = "as-root"


@dataclass
class Failure:
    """Something went wrong with *path*.  True skips it, False stops, and
    :data:`AS_ROOT`, when *elevate* says it may be, does it again as root.

    *reason* may be a callable giving a template for *values*, so that a
    worker thread names a message that is put into words on the loop, where
    the language is read.
    """

    path: Path | Location
    reason: str | Callable[[], str]
    values: dict[str, Any] = field(default_factory=dict)
    #: The step was refused permission on the disk and is not root's yet.
    elevate: bool = False

    @property
    def message(self) -> str:
        """:attr:`reason` in words, its values filled in: read on the loop, where the language is."""
        if callable(self.reason):
            text = self.reason()
            return text.format(**self.values) if self.values else text
        return self.reason


@dataclass
class CreateDirectory:
    """``dlQueryCreateDir``: the target directory does not exist.  True makes it."""

    path: Path | Location


# -- the shared state ------------------------------------------------------------


#: What the copy box says beside the file (``CopyJob.note``), set on the
#: thread and put into words on the loop: DN's ``dlFC_Exists`` (*Skip*),
#: ``dlFC_Older`` (*Refresh*) and ``dlDeletingSource`` (a move).
NOTE_EXISTS = "exists"
NOTE_OLDER = "older"
NOTE_DELETING = "deleting"


class CopyJob(Job):
    """A running copy, as the thread doing it and the loop watching it see it."""

    def __init__(self, asker: Callable[[Any], Any] | None = None) -> None:
        super().__init__(asker)
        #: Bytes in everything to be copied, once :func:`run` has measured.
        self.total_bytes = 0
        self.done_bytes = 0
        #: The file in hand, and how far into it.
        self.source = ""
        self.dest = ""
        self.file_bytes = 0
        self.file_done = 0
        #: True while the sources are being measured (DN's *Checking
        #: directories...*).
        self.measuring = True
        #: One of the ``NOTE_*`` words, or ``""``: what the box says about
        #: the entry in hand.  Cleared as each entry begins.
        self.note = ""
        #: True while an archive written into is packed (``ArchiveDrive.finish``):
        #: ``source`` is the member, ``dest`` the archive.
        self.packing = False
        #: What a move took where, for File > Undo: the largest piece that
        #: went whole, ``(source, dest)`` -- a directory renamed or made anew
        #: is one pair, one merged into a directory already there leaves its
        #: children's.  An append is never in it (it cannot be taken back).
        self.moved: list[tuple[Location, Location]] = []
        #: How many of those replaced a file that was there (gone for good).
        self.replaced = 0
        #: What a copy made, for File > Undo: ``(dest, fingerprint)`` -- the
        #: largest piece made whole, as :attr:`moved`; a directory's
        #: fingerprint lists everything under it
        #: (:mod:`navigator.lib.file_ops.uncopy`).  Nothing copied over or
        #: appended to is in it.
        self.copied: list[tuple[Location, Any]] = []
        #: How many files a copy overwrote (gone for good).
        self.overwritten = 0
        #: Where the first source done in full went: what the panel showing
        #: its directory puts the cursor on after, as F7's on its directory.
        self.first_target: Location | None = None
        #: *Preserve attributes*: the copies whose times, mode or owner could
        #: not be kept -- ``(shown path, reason)``, the first
        #: :data:`ATTRIBUTES_KEPT` of them -- and how many in all.  The copy
        #: goes on regardless, as ``cp -p`` does; the loop says it after.
        self.attributes_lost: list[tuple[str, str]] = []
        self.attributes_lost_count = 0

    def lost_attributes(self, path: Any, error: BaseException) -> None:
        """*path*'s attributes could not all be kept: *error* why."""
        self.attributes_lost_count += 1
        if len(self.attributes_lost) < ATTRIBUTES_KEPT:
            reason = getattr(error, "strerror", None) or str(error) or type(error).__name__
            self.attributes_lost.append((str(shown(path)), reason))


#: How many of the attributes not kept a copy remembers, to say the first.
ATTRIBUTES_KEPT = 100


# -- the target ----------------------------------------------------------------


def has_wildcards(text: str) -> bool:
    return "*" in text or "?" in text


def _split_ext(name: str) -> tuple[str, str | None]:
    """``"a.tar.gz"`` -> ``("a.tar", "gz")``; a dot-file's leading dot is not one."""
    dot = name.rfind(".")
    if dot <= 0:
        return name, None
    return name[:dot], name[dot + 1 :]


def _apply_part(source: str, pattern: str) -> str:
    out: list[str] = []
    for index, char in enumerate(pattern):
        if char == "*":
            out.append(source[index:])
            break
        if char == "?":
            out.append(source[index : index + 1])
        else:
            out.append(char)
    return "".join(out)


def apply_mask(name: str, mask: str) -> str:
    """DN's ``MkName``: *name* renamed by *mask*, part by part.

    ``*`` takes the rest of the source's part from where it stands, ``?`` the
    source's character in its place, and anything else is itself; the name
    and the extension are masked separately, as DOS did.

    A mask with no dot masks the whole name, which ``*`` alone therefore
    keeps -- a departure: DN padded the mask to 8.3 (``Norm12``), so a
    dotless one had a blank extension and ``*`` stripped every file's.  A
    POSIX name has no 8.3 split.  The ``*`` itself stays DN's positional
    one, over the whole name: it takes the source from its own position and
    ignores what follows it (``bak_*`` on ``report.txt`` is ``bak_rt.txt``,
    ``*_old`` changes nothing).
    """
    mask_stem, mask_ext = _split_ext(mask)
    if mask_ext is None:
        return _apply_part(name, mask)
    stem, ext = _split_ext(name)
    new_stem = _apply_part(stem, mask_stem)
    new_ext = _apply_part(ext or "", mask_ext)
    return f"{new_stem}.{new_ext}" if new_ext else new_stem


@dataclass
class Destination:
    """Where each source goes: into *directory*, named as :meth:`name_for` says.

    *directory* is a :class:`~pathlib.Path` on the disk and a
    :class:`~navigator.lib.drives.Location` anywhere else.
    """

    directory: Path | Location
    #: The new name of a single source, or ``""`` to keep each source's own.
    name: str = ""
    #: A rename mask, or ``""``.
    mask: str = ""
    #: True when *directory* does not exist yet and has to be made.
    create: bool = False

    def name_for(self, source: Path | Location) -> str:
        """The name *source* gets at the destination: the single new name, else the rename mask applied,
        else its own."""
        if self.name:
            return self.name
        if self.mask:
            return apply_mask(source.name, self.mask) or source.name
        return source.name

    def path_for(self, source: Path | Location) -> Path | Location:
        """Where *source* goes: :attr:`directory` and :meth:`name_for`."""
        return self.directory / self.name_for(source)


def target_location(target: str, cwd: Path | Location) -> Location:
    """The dialog's target line as a location: a URL is where it says, a
    plain absolute path the disk -- as in DN only a prefix (``LINK:``) took
    a copy off it -- and anything else is relative to *cwd*, on its drive.
    ``~`` is the local home."""
    text = target.strip()
    archived = Location.parse(text)
    if "://" in text or archived.outer is not None:
        # A URL, or a place in an archive (``/dir/a.zip#/inside``).
        return archived
    if text.startswith("~"):
        text = os.path.expanduser(text)
    if os.path.isabs(text):
        return Location.of(Path(text))
    return Location.of(cwd) / text


def resolve_target(target: str, sources: list[Path | Location], cwd: Path | Location) -> Destination:
    """Read the dialog's target line as DN's ``CopyDialog`` read it -- but
    for several sources and a plain name not there, which is a directory to
    create, where DN made it the mask every file was renamed to (a
    departure: that kept one file of N).

    Asks the drive whether directories are there, so a thread runs it once
    the target may be remote.
    """
    location = target_location(target, cwd)
    drive = drive_of(location)
    if target.strip().endswith("/") or drive.is_dir(location):
        return Destination(shown(location), create=not drive.is_dir(location))
    parent = location.parent
    if has_wildcards(location.name):
        return Destination(shown(parent), mask=location.name, create=not drive.is_dir(parent))
    if len(sources) == 1:
        return Destination(shown(parent), name=location.name, create=not drive.is_dir(parent))
    # A departure: DN's ``Mask := Nm+Xt`` sent every file to this one name.
    return Destination(shown(location), create=True)


def in_place_name(target: str, sources: list[Path | Location],
                  cwd: Path | Location) -> Callable[[Any], str] | None:
    """DN's SoftMode: for a move out of a *Find:* listing, how each source is
    renamed beside itself -- or None when the line says somewhere else.

    DN set ``cpoDirEmpty`` for a line with no directory part, one naming a
    directory having become one first, and a move from its temporary or
    find drive with it renamed each file in its own directory
    (``FILECOPY.PAS:2333``, ``:1799``).  So: no ``/``, not ``~``, not an
    existing directory; then a mask, or a plain name for one source.  Several
    to a plain name stay a directory to create (:func:`resolve_target`'s
    departure).  Asks the drive, so a thread runs it."""
    text = target.strip()
    if not text or "/" in text or text.startswith("~") or "://" in text:
        return None
    location = target_location(text, cwd)
    if drive_of(location).is_dir(location):
        return None
    if has_wildcards(text):
        return lambda source: apply_mask(source.name, text) or source.name
    if len(sources) == 1:
        return lambda source: text
    return None


# -- the work --------------------------------------------------------------------


def run(request: CopyRequest, job: CopyJob, cwd: Path | Location) -> list[Path | Location]:
    """Copy (or move) what *request* says; answer the sources done in full.

    A source skipped, or one that failed in part, is not in the answer -- the
    file manager untags only what went, once the copy ends: a departure, DN
    deselected each as it finished (``cmCopyUnselect``).  The end is DN's, and
    a directory with anything skipped inside keeps its tag to try again.
    Stopped, what went whole is still answered.
    The sources and the target may be on any drives
    (:mod:`navigator.lib.drives`): the work is the same steps, asked of each
    end's drive.
    """
    return _Copier(request, job, cwd).run()


class Elevated:
    """What a worker that may go on as root keeps: once *As root* is answered,
    every step on the disk after it is the root helper's, without asking
    again (DN's *All*)."""

    elevated = False

    def _drive_of(self, location: Location) -> Any:
        if self.elevated and location.is_local:
            from navigator.lib.drives.root import ROOT_DRIVE

            return ROOT_DRIVE
        return drive_of(location)

    def _offer(self, location: Path | Location, error: BaseException) -> bool:
        """Whether a failure of *error* at *location* may be answered *As root*."""
        from navigator.lib.system.elevate import refused

        local = not isinstance(location, Location) or location.is_local
        return local and not self.elevated and refused(error)

    def _try(self, path: Location, step: Callable[[], Any], *, passing: tuple[int, ...] = (),
             what: str | None = None, to: Any = None) -> bool:
        """*step*, done again as root if the user answers so: True once it
        went, False when it failed and was skipped.  An error whose errno is
        in *passing* is raised for the caller.  *what* names the step for the
        box (:func:`step_failure`), *to* a rename's other end."""
        while True:
            try:
                step()
                return True
            except OSError as error:
                if error.errno in passing:
                    raise
                if not self._failed(path, error, what=what, to=to):
                    return False

    def _finish_as_root(self, place: Location, error: OSError, drive: Any) -> bool | None:
        """``finish_drives``' *elevate*: an archive on the disk whose rewrite
        was refused permission, offered *As root* -- True to finish it again
        through the root helper (``ArchiveDrive.go_root``), False skipped.
        None for any other failure, which is said as it was."""
        from navigator.lib.system.elevate import refused

        go_root = getattr(drive, "go_root", None)
        outer = getattr(drive, "outer", None)
        if (go_root is None or outer is None or not outer.is_local or getattr(drive, "as_root", False)
                or not refused(error)):
            return None
        answer = self._ask(Failure(shown(outer), error_message(error), elevate=True))
        if answer != AS_ROOT:
            return False
        try:
            go_root(self.job)
        except OSError as again:
            self._ask(Failure(shown(outer), error_message(again)))
            return False
        return True

    def _release(self) -> None:
        """The operation is over: root's helper let go of, as ``root_timeout`` says."""
        if self.elevated:
            from navigator.lib.system.elevate import ELEVATION

            ELEVATION.release()

    def _failed(self, path: Location, error: OSError, *, what: str | None = None, to: Any = None,
                at: Any = None) -> bool:
        """Say *error* at *path*: True to try it again (now as root), False
        skipped.  *what* names the step (:func:`step_failure`), said of *at*
        when the box names another place than the one *As root* is offered
        for."""
        failure = step_failure(what, path if at is None else at, error, to=to)
        failure.elevate = self._offer(path, error)
        answer = self._ask(failure)
        if answer == AS_ROOT:
            self.elevated = True
            return True
        return False


def _cross_device(location: Location) -> OSError:
    """What a rename between two drives fails with: ``EXDEV``, as the kernel
    says it between two file systems, so a move falls back the same way."""
    return OSError(errno.EXDEV, os.strerror(errno.EXDEV), str(location))


class _Copier(Elevated):
    def __init__(self, request: CopyRequest, job: CopyJob, cwd: Path | Location) -> None:
        self.request = request
        self.job = job
        self.cwd = cwd
        #: The copy mode, which a sticky answer to *Ask* replaces.
        self.mode = request.mode
        self.follow = bool(request.options & FOLLOW_LINKS)
        self.preserve = bool(request.options & PRESERVE)
        self.check_free = bool(request.options & CHECK_FREE)
        self.flush = request.flush
        self.move = request.move
        self._root = hasattr(os, "geteuid") and os.geteuid() == 0
        #: The directories being copied, by identity: a loop through a
        #: followed link is refused rather than copied for ever.
        self._walking: set[tuple[Any, ...]] = set()
        #: Set by the first ``EXDEV``: a move that has to copy stops trying to
        #: rename each directory under the one that could not be.
        self._cross_device = False
        #: A move into an archive: each source's removal held, ``(source,
        #: is_dir)`` in order, until the archive is written -- a pack that
        #: fails or is stopped then loses nothing.  None for any other copy.
        self._held: list[tuple[Location, bool]] | None = None

    @property
    def is_root(self) -> bool:
        """Whether owners can be given: root, or root's helper."""
        return self._root or self.elevated

    # -- asking ------------------------------------------------------------------

    def _ask(self, question: Any) -> Any:
        if self.job.stopped:
            raise Stopped
        answer = self.job.ask(question)
        if answer is None or answer is False:
            raise Stopped
        return answer

    def _fail(self, path: Location, message: str | Callable[[], str], **values: Any) -> bool:
        """Say what went wrong with *path*; False, as a skipped source is, or stop."""
        self._ask(Failure(shown(path), message, values))
        return False

    def _checkpoint(self) -> None:
        self.job.wait_while_paused()
        if self.job.stopped:
            raise Stopped

    # -- the drives --------------------------------------------------------------

    def _stat(self, location: Location) -> Any:
        drive = self._drive_of(location)
        return drive.stat(location) if self.follow else drive.lstat(location)

    @staticmethod
    def _identity(location: Location, st: Any) -> tuple[Any, ...]:
        """What tells one directory from another: its device and inode, or
        on a drive without them its site and path."""
        if st.st_ino:
            return (location.site, st.st_dev, st.st_ino)
        return (location.site, str(location.path))

    def _rename(self, source: Location, dest: Location, *, replace: bool) -> None:
        """A rename on one drive; ``EXDEV`` between two."""
        if source.site != dest.site or source.outer != dest.outer:
            raise _cross_device(source)
        drive = self._drive_of(source)
        if replace:
            drive.replace(source, dest)
        else:
            drive.rename(source, dest)

    # -- the whole ---------------------------------------------------------------

    def _record(self, source: Location, dest: Location, *, replaced: bool = False) -> None:
        """*source* moved to *dest* (:attr:`CopyJob.moved`)."""
        self.job.moved.append((source, dest))
        if replaced:
            self.job.replaced += 1

    def _made(self, dest: Location, action: str) -> None:
        """*dest* copied (:attr:`CopyJob.copied`): new, or over a file that was there."""
        if action == "overwrite":
            self.job.overwritten += 1
            return
        if action != "new":
            return
        try:
            st = self._drive_of(dest).lstat(dest)
        except OSError:
            return
        self.job.copied.append((dest, uncopy.fingerprint(st)))

    def _remove_source(self, source: Location, *, directory: bool = False) -> bool:
        """A moved *source* deleted -- or, into an archive, held until it is written."""
        if self._held is not None:
            self._held.append((source, directory))
            return True
        self.job.note = NOTE_DELETING
        if directory:
            return self._try(source, lambda: self._drive_of(source).rmdir(source), what="erase-directory")
        return self._try(source, lambda: self._drive_of(source).unlink(source), what="erase")

    def _remove_held(self, outer: Location) -> None:
        """The held removals made, once the archive at *outer* is written --
        none while it still has changes to write, its rewrite having failed."""
        from navigator.lib.drives import archive

        held, self._held = self._held or [], None
        drive = archive.find(outer)
        if drive is not None and drive.dirty:
            return
        for source, directory in held:
            try:
                self._remove_source(source, directory=directory)
            except Stopped:
                return

    def run(self) -> list[Path | Location]:
        request, job = self.request, self.job
        done: list[Path | Location] = []
        opened = None
        outer = None
        places: list[Any] = []
        try:
            if request.pairs is not None:
                pairs = list(request.pairs)
                places = [place for pair in pairs for place in pair]
                for each in request.directories or ():
                    self._checkpoint()
                    directory = Location.of(each)
                    self._try(directory, lambda: self._drive_of(directory).makedirs(directory), what="mkdir")
            elif self.move and request.from_listing and (
                    namer := in_place_name(request.target, request.sources, self.cwd)) is not None:
                # DN's SoftMode: each renamed where it is.
                pairs = [(source, Location.of(source).parent / namer(Location.of(source)))
                         for source in request.sources]
                places = list(request.sources)
            else:
                target = target_location(request.target, self.cwd)
                opened = _open_target_archive(target, request.archive)
                outer = target.outer
                if self.move and outer is not None:
                    self._held = []
                destination = resolve_target(request.target, request.sources, self.cwd)
                if destination.create:
                    directory = Location.of(destination.directory)
                    self._ask(CreateDirectory(destination.directory))
                    if not self._try(directory, lambda: self._drive_of(directory).makedirs(directory),
                                     what="mkdir"):
                        return done
                pairs = [(source, destination.path_for(source)) for source in request.sources]
                places = [*request.sources, destination.directory]
            job.total_bytes = sum(self._measure(Location.of(source)) for source, _ in pairs)
            job.measuring = False
            for source, target in pairs:
                self._checkpoint()
                if self._transfer(Location.of(source), Location.of(target)):
                    done.append(source)
                    if job.first_target is None:
                        job.first_target = Location.of(target)
            if outer is not None:
                job.packing, job.dest = True, str(shown(outer))
            finish_drives(places, self._fail, self._finish_as_root, job=job if outer is not None else None)
            job.packing = False
            if outer is not None and self._held is not None:
                self._remove_held(outer)
        except Stopped:
            if job.packing:
                # Stopped while packing: the archive as it was, and nothing moved.
                discard_drives(places)
                done.clear()
                job.moved.clear()
                job.copied.clear()
            else:
                # What went in full stays, as it would on a disk.
                paired = [place for pair in request.pairs or () for place in pair]
                finish_drives([*request.sources, *paired, Location.of(self.cwd)], None)
                if outer is not None and self._held is not None:
                    self._remove_held(outer)
        finally:
            job.measuring = job.packing = False
            self._release()
            if opened is not None:
                from navigator.lib.drives import archive

                archive.release_unheld(opened)
        return done

    def _measure(self, path: Location) -> int:
        """Bytes in *path*, which the progress window's total gauge counts in."""
        total = 0
        seen: set[tuple[Any, ...]] = set()
        stack = [path]
        while stack:
            self._checkpoint()
            current = stack.pop()
            try:
                st = self._stat(current)
            except OSError:
                continue
            if stat.S_ISDIR(st.st_mode):
                key = self._identity(current, st)
                if key in seen:
                    continue
                seen.add(key)
                try:
                    stack.extend(current / name for name in self._drive_of(current).names(current))
                except OSError:
                    continue
            elif stat.S_ISREG(st.st_mode):
                total += st.st_size
        return total

    # -- one entry ---------------------------------------------------------------

    def _transfer(self, source: Location, dest: Location) -> bool:
        self._checkpoint()
        self.job.note = ""
        while True:
            try:
                st = self._stat(source)
                break
            except OSError as error:
                if not self._failed(source, error):
                    return False
        if stat.S_ISDIR(st.st_mode):
            return self._directory(source, dest, st)
        if stat.S_ISLNK(st.st_mode):
            return self._link(source, dest, st)
        if stat.S_ISREG(st.st_mode):
            return self._file(source, dest, st)
        return self._fail(source, lambda: tr("{name} is not a regular file"), name=source.name)

    def _same(self, source: Location, dest: Location) -> bool:
        if source.site != dest.site:
            return False
        return self._drive_of(source).same_file(source, dest)

    # -- directories -------------------------------------------------------------

    def _directory(self, source: Location, dest: Location, st: Any) -> bool:
        source_drive, dest_drive = self._drive_of(source), self._drive_of(dest)
        if source.site == dest.site and source.outer == dest.outer:
            real_source = source_drive.realpath(source)
            real_dest = (dest_drive.realpath(dest) if dest_drive.exists(dest)
                         else dest_drive.realpath(dest.parent) / dest.name)
            if real_dest == real_source and self.move:
                # Moved onto itself: passed over without a word, as DN's
                # ``Exit`` for ``S1 = S2`` in a move (``FILECOPY.PAS:1809``).
                self.job.done_bytes += self._measure(source)
                return False
            if real_dest == real_source or real_source.path in real_dest.path.parents:
                return self._fail(source, lambda: tr("Cannot copy directory {name} into itself"),
                                  name=source.name)
        key = self._identity(source, st)
        if key in self._walking:
            return self._fail(source, lambda: tr("{where} loops back on itself"), where=shown(source))
        if self.request.flatten:
            return self._flattened(source, dest.parent, key)
        if dest_drive.is_link(dest) or (dest_drive.exists(dest) and not dest_drive.is_dir(dest)):
            return self._fail(dest, lambda: tr("Can not overwrite {name} with a directory"), name=dest.name)
        if self.move and not self._cross_device and not dest_drive.exists(dest):
            size = self._measure(source)
            try:
                if not self._try(source, lambda: self._rename(source, dest, replace=False),
                                 passing=(errno.EXDEV,), what="rename", to=dest):
                    return False
                self.job.done_bytes += size
                self._record(source, dest)
                return True
            except OSError:
                # Every directory under this one is across the same line.
                self._cross_device = True
        self._walking.add(key)
        mark, copy_mark = len(self.job.moved), len(self.job.copied)
        try:
            made = False

            def make() -> None:
                nonlocal made
                drive = self._drive_of(dest)
                if not drive.exists(dest):
                    # Writable by us whatever the source says, so the copy
                    # can fill it; the source's own mode comes after.
                    drive.mkdir(dest, (st.st_mode & 0o7777) | 0o700)
                    made = True

            if not self._try(dest, make, what="mkdir"):
                return False
            children: list[str] = []

            def listing() -> None:
                children[:] = sorted(self._drive_of(source).names(source))

            if not self._try(source, listing, what="list"):
                return False
            complete = True
            for name in children:
                if not self._transfer(source / name, dest / name):
                    complete = False
            if self.preserve:
                self._attributes(source, dest, st)
            elif made and st.st_mode & 0o700 != 0o700:
                # The owner's bits added above, taken back off: a plain copy
                # of a directory has the source's mode less the umask, as cp's.
                try:
                    self._drive_of(dest).chmod(dest, st.st_mode & 0o7777 & ~_UMASK)
                except OSError:
                    pass
            if self.move and complete:
                if not self._remove_source(source, directory=True):
                    return False
                if made:
                    # Made anew and emptied: the directory went whole.
                    del self.job.moved[mark:]
                    self._record(source, dest)
                return True
            if not self.move and made and complete:
                # Made whole: one record, listing everything under it.
                children = self.job.copied[copy_mark:]
                del self.job.copied[copy_mark:]
                self.job.copied.append((dest, uncopy.collapse(dest, children)))
            return complete
        finally:
            self._walking.discard(key)

    def _flattened(self, source: Location, into: Location, key: tuple[Any, ...]) -> bool:
        """What is in *source*, all the way down, straight into *into*."""
        self._walking.add(key)
        try:
            children: list[str] = []

            def listing() -> None:
                children[:] = sorted(self._drive_of(source).names(source))

            if not self._try(source, listing, what="list"):
                return False
            complete = True
            for name in children:
                if not self._transfer(source / name, into / name):
                    complete = False
            return complete
        finally:
            self._walking.discard(key)

    # -- links -------------------------------------------------------------------

    def _link(self, source: Location, dest: Location, st: Any) -> bool:
        """A link recreated as a link, pointing where the original pointed."""
        dest_drive = self._drive_of(dest)
        self.job.source, self.job.dest = str(source), str(dest)
        self.job.file_bytes = self.job.file_done = 0
        replaced = False
        action = "new"
        if dest_drive.lexists(dest):
            if self._same_link(source, dest):
                if self.move:
                    return False  # DN's ``Exit``: a move onto itself, said nothing of
                return self._fail(source, lambda: tr("{name} can not be copied to itself"), name=source.name)
            action, dest = self._resolve_existing(source, dest, st)
            if action == "skip":
                return False
            if action == "append":
                return self._fail(source, lambda: tr("Can not append to {name}: it is a link"), name=dest.name)
            replaced = action == "overwrite"
        if self.move:
            try:
                renamed = self._try(source, lambda: self._rename(source, dest, replace=True),
                                    passing=(errno.EXDEV,), what="rename", to=dest)
                if renamed:
                    self._record(source, dest, replaced=replaced)
                return renamed
            except OSError:
                pass  # across drives: made anew below

        def relink() -> None:
            source_drive, dest_drive = self._drive_of(source), self._drive_of(dest)
            target = source_drive.readlink(source)
            if dest_drive.lexists(dest):
                dest_drive.unlink(dest)
            dest_drive.symlink(target, dest)

        if not self._try(source, relink, what="create"):
            return False
        dest_drive = self._drive_of(dest)
        if self.preserve:
            try:
                dest_drive.utime(dest, st.st_atime_ns, st.st_mtime_ns, follow=False)
            except NotImplementedError:
                pass
            except OSError as error:
                if error.errno not in UNSUPPORTED:
                    self.job.lost_attributes(dest, error)
            if self.is_root:
                try:
                    dest_drive.chown(dest, st.st_uid, st.st_gid, follow=False)
                except OSError as error:
                    if error.errno not in UNSUPPORTED:
                        self.job.lost_attributes(dest, error)
        if self.move:
            if not self._remove_source(source):
                return False
            self._record(source, dest, replaced=replaced)
        else:
            self._made(dest, action)
        return True

    def _same_link(self, source: Location, dest: Location) -> bool:
        if source.site != dest.site or source.outer != dest.outer:
            return False
        drive = self._drive_of(source)
        try:
            a, b = drive.lstat(source), drive.lstat(dest)
        except OSError:
            return False
        if not a.st_ino:
            return source.normalized() == dest.normalized()
        return (a.st_dev, a.st_ino) == (b.st_dev, b.st_ino)

    # -- files -------------------------------------------------------------------

    def _resolve_existing(self, source: Location, dest: Location, st: Any) -> tuple[str, Location]:
        """What to do about *dest* being there: the action, and where to.

        Loops while *Ask* is answered with a rename to a name that is taken
        too.  A directory in the way is refused rather than asked about, as
        DN's ``dlFCNotOverDir`` was.
        """
        while True:
            try:
                existing = self._drive_of(dest).lstat(dest)
            except FileNotFoundError:
                return "new", dest
            except OSError as error:
                if self._failed(dest, error):
                    continue
                return "skip", dest
            if stat.S_ISDIR(existing.st_mode):
                self._fail(dest, lambda: tr("Can not overwrite directory {name}"), name=dest.name)
                return "skip", dest
            mode = self.mode
            if mode == OVERWRITE:
                return "overwrite", dest
            if mode == APPEND:
                return "append", dest
            if mode == SKIP:
                self.job.note = NOTE_EXISTS
                return "skip", dest
            if mode == REFRESH:
                if existing.st_mtime >= st.st_mtime:
                    self.job.note = NOTE_OLDER
                    return "skip", dest
                return "overwrite", dest
            answer = self._ask(Overwrite(
                shown(source), shown(dest), st.st_size, st.st_mtime, existing.st_size, existing.st_mtime,
            ))
            if answer.action == "rename":
                # DN's ``InputBox`` held the whole destination (``P^.NewName``),
                # so the file may go elsewhere: read as the Copy dialog's line,
                # a bare name staying beside the old one.  Taken too, asked again.
                if answer.name:
                    dest = target_location(answer.name, dest.parent)
                continue
            if answer.all:
                self.mode = {"overwrite": OVERWRITE, "append": APPEND, "skip": SKIP}[answer.action]
            return answer.action, dest

    def _file(self, source: Location, dest: Location, st: Any) -> bool:
        job = self.job
        dest_drive = self._drive_of(dest)
        job.source, job.dest = str(source), str(dest)
        job.file_bytes, job.file_done = st.st_size, 0
        if dest_drive.lexists(dest) and self._same(source, dest):
            job.done_bytes += st.st_size
            if self.move:
                # Passed over without a word, as DN's ``Exit`` for ``S1 = S2``
                # in a move (``FILECOPY.PAS:1809``); a copy is told.
                return False
            return self._fail(source, lambda: tr("{name} can not be copied to itself"), name=source.name)
        action, dest = self._resolve_existing(source, dest, st)
        job.dest = str(dest)
        if action == "skip":
            job.done_bytes += st.st_size
            return False
        if self.move and action != "append":
            # A rename first, and no free-space question for it: it writes no
            # bytes, as DN's ``DoRename`` never reached ``MaxWrite``.  Only
            # when it cannot (``EXDEV``) is the file copied -- and checked.
            try:
                renamed = self._try(source, lambda: self._rename(source, dest, replace=True),
                                    passing=(errno.EXDEV,), what="rename", to=dest)
                job.done_bytes += st.st_size
                if renamed:
                    job.file_done = st.st_size
                    self._record(source, dest, replaced=action == "overwrite")
                return renamed
            except OSError:
                pass  # across drives: copied and deleted
        if not self._room_for(dest, st):
            return False
        if not self._copy_bytes(source, dest, st, append=action == "append"):
            return False
        # An appended file is the target's, written to now: DN's ``$FD``/``$FE``
        # skipped ``SetFTime`` and the source's attributes, so *Preserve
        # attributes* leaves its time, mode and owner alone.
        if self.preserve and action != "append":
            self._attributes(source, dest, st)
        if self.move:
            if not self._remove_source(source):
                return False
            if action != "append":
                self._record(source, dest, replaced=action == "overwrite")
        else:
            self._made(dest, action)
        return True

    def _room_for(self, dest: Location, st: Any) -> bool:
        """*Check free space*: room on *dest*'s drive for *st*'s bytes, else
        ``NoRoom`` asked and the file passed over.  Only where bytes are
        written -- a copy, an append, a move across drives."""
        if not self.check_free:
            return True
        free = self._drive_of(dest).free_bytes(dest.parent)
        if free is not None and free < st.st_size:
            self._ask(NoRoom(shown(dest), st.st_size, free, _drive_name(dest)))
            self.job.done_bytes += st.st_size
            return False
        return True

    def _copy_bytes(self, source: Location, dest: Location, st: Any, *, append: bool) -> bool:
        job = self.job
        start_done = job.done_bytes
        while True:
            source_drive, dest_drive = self._drive_of(source), self._drive_of(dest)
            job.done_bytes = start_done
            # What a failure removes: only a file this attempt wrote to -- a
            # half-written copy is worse than none, and nothing of a file
            # appended to can be told apart from what was there.  An open
            # that failed has touched nothing, and the file is the user's.
            existed = wrote = False
            lifted = None
            # Which step a failure is said of (DN's boxes named it).
            stage = _Stage("open")
            try:
                with source_drive.open_read(source) as reader:
                    stage.now = "create"
                    existed = dest_drive.lexists(dest)
                    if existed:
                        lifted = self._lift_read_only(dest)
                    with dest_drive.open_write(dest, append=append, mode=st.st_mode & 0o777) as writer:
                        wrote = True
                        stream(stage.reading(reader), writer, job)
                        stage.now = "write"
                        if self.flush:
                            dest_drive.sync(writer)
                return True
            except Stopped:
                if wrote and (not append or not existed):
                    _remove_quietly(dest, dest_drive)
                raise
            except OSError as error:
                if wrote and (not append or not existed):
                    _remove_quietly(dest, dest_drive)
                job.done_bytes = start_done + st.st_size
                said_of = source if stage.now in ("open", "read") else dest
                if not self._failed(source, error, what=stage.now, at=said_of):
                    return False
            finally:
                if lifted is not None and dest_drive.lexists(dest):
                    try:
                        dest_drive.chmod(dest, lifted)
                    except (OSError, NotImplementedError) as error:
                        if isinstance(error, OSError) and error.errno not in UNSUPPORTED:
                            job.lost_attributes(dest, error)

    def _lift_read_only(self, dest: Location) -> int | None:
        """DN's ``TrySetArch``: a target marked read-only made writable for an
        overwrite or an append, the overwrite question (or the mode chosen)
        being the confirmation, as it was in DN.  Its old mode, to put back
        after (DN's ``$FE``; an overwrite with *Preserve attributes* then
        takes the source's, DN's ``$FF``); None when nothing was lifted.

        Read-only on POSIX is the owner's write bit clear (as the editor's
        ``marked_read_only`` reads it).  Somebody else's file cannot be
        changed: nothing is lifted, the open is refused and *As root*
        offered.  *Hidden* and *System* have no POSIX meaning."""
        drive = self._drive_of(dest)
        try:
            info = drive.stat(dest)
            if not stat.S_ISREG(info.st_mode) or info.st_mode & stat.S_IWUSR:
                return None
            mode = stat.S_IMODE(info.st_mode)
            drive.chmod(dest, mode | stat.S_IWUSR)
        except (OSError, NotImplementedError):
            return None
        return mode

    def _attributes(self, source: Location, dest: Location, st: Any) -> None:
        """*Preserve attributes*: mode, times and, as root, the owner -- what
        cannot be kept noted on the job (``CopyJob.lost_attributes``), the copy
        itself never failed over it."""
        dest_drive = self._drive_of(dest)
        try:
            dest_drive.copy_attributes(self._drive_of(source), source, dest, st, follow=self.follow)
        except NotImplementedError:
            pass
        except OSError as error:
            if error.errno not in UNSUPPORTED:
                self.job.lost_attributes(dest, error)
        if self.is_root:
            try:
                dest_drive.chown(dest, st.st_uid, st.st_gid)
            except OSError as error:
                if error.errno not in UNSUPPORTED:
                    self.job.lost_attributes(dest, error)


def _open_target_archive(target: Location, options: Any = None) -> Location | None:
    """A copy into an archive not open yet: opened -- or, named but not there,
    made empty (DN's ``ArchiveFiles``, packing by the target's name, as
    *options* say) -- for the copy.  Its location, to let go of after; None
    for any other target."""
    from navigator.lib.drives import archive

    outer = target.outer
    if outer is None or archive.find(outer) is not None:
        return None
    try:
        drive = archive.open_archive(outer, create=True, options=options,
                                     password=getattr(options, "password", ""))
    except (archive.NotAnArchive, OSError):
        return None  # said by the steps that fail
    if options is not None:
        drive.level = options.level  # what is added to one there already, too
    return outer


def finish_drives(places: list[Any], fail: Callable[..., Any] | None,
                  elevate: Callable[[Location, OSError, Any], bool | None] | None = None,
                  *, job: Any = None) -> None:
    """``Drive.finish`` once on each drive *places* are on: an archive
    written into or erased in is written anew, counted into *job* when
    given.  A failure is said through *fail* (or passed over without one).
    *elevate(place, error, drive)*, given, is asked first: True to finish
    again (now as root), False when it has said the failure itself, None to
    leave it to *fail*."""
    seen: set[int] = set()
    for place in places:
        try:
            drive = drive_of(Location.of(place))
        except OSError:
            continue
        if id(drive) in seen:
            continue
        seen.add(id(drive))
        while True:
            try:
                drive.finish(job)
            except OSError as error:
                answer = None if elevate is None else elevate(Location.of(place), error, drive)
                if answer is True:
                    continue
                if answer is None and fail is not None:
                    fail(Location.of(place), error_message(error))
            break


def discard_drives(places: list[Any]) -> None:
    """Each archive *places* are in, its unwritten changes dropped: a copy
    into it stopped while it was being packed."""
    seen: set[int] = set()
    for place in places:
        try:
            drive = drive_of(Location.of(place))
        except OSError:
            continue
        discard = getattr(drive, "discard", None)
        if discard is None or id(drive) in seen:
            continue
        seen.add(id(drive))
        discard()


def stream(reader: IO[bytes], writer: IO[bytes], job: Any, chunk: int | None = None) -> None:
    """*reader*'s bytes into *writer*, *chunk* at a time: the inner loop of
    every copy, whichever drives its ends are on.  Counts into *job*'s
    ``file_done`` and ``done_bytes``, and stops (:class:`Stopped`) between
    chunks when *job* is paused or stopped.  *chunk* is :data:`CHUNK` unless
    given, read at the call."""
    chunk = chunk or CHUNK
    while True:
        job.wait_while_paused()
        if job.stopped:
            raise Stopped
        data = reader.read(chunk)
        if not data:
            break
        writer.write(data)
        job.file_done += len(data)
        job.done_bytes += len(data)


def error_message(error: OSError) -> str:
    """``name: reason``, as an error box shows an ``OSError``."""
    name = Path(error.filename).name if error.filename else ""
    reason = error.strerror or str(error)
    return f"{name}: {reason}" if name else reason


class _Stage:
    """The step of a copy a failure is said of: ``open``, ``create``,
    ``read`` or ``write``; :meth:`reading` tells the last two apart."""

    def __init__(self, now: str) -> None:
        self.now = now

    def reading(self, reader: Any) -> Any:
        stage = self

        class Reading:
            def read(self, size: int = -1) -> bytes:
                stage.now = "read"
                data = reader.read(size)
                stage.now = "write"
                return data

        return Reading()


#: What each step's box says (DN's ``dlFBBNoOpen``, ``dlFBBNotReadSource``,
#: ``erCantCreateFile``, ``dlFBBNoWrite``, ``dlFBBDiskFull2``,
#: ``dlFCNoRename1/2``, ``dlFCNoCreateDir``, ``dlErasingNoFile``,
#: ``dlEraseCantDelDir``; ``list`` is Navigator's own), the system's reason
#: on the last line.  Templates, put into words on the loop.
_STEP_TEXT: dict[str, Callable[[], str]] = {
    "open": lambda: tr("Could not open the file {path}\n{reason}"),
    "read": lambda: tr("Could not read source file {path}\n{reason}"),
    "create": lambda: tr("Could not create the file {path}\n{reason}"),
    "write": lambda: tr("Could not write to file {path}\n{reason}"),
    "full": lambda: tr("Disk full\n{path}"),
    "rename": lambda: tr("Could not rename file {path}\nto {to}\n{reason}"),
    "mkdir": lambda: tr("Could not create the directory {path}\n{reason}"),
    "erase": lambda: tr("Could not erase the file {path}\n{reason}"),
    "erase-directory": lambda: tr("Could not delete the directory {path}\n{reason}"),
    "list": lambda: tr("Could not read the directory {path}\n{reason}"),
}


def step_failure(what: str | None, path: Any, error: OSError, *, to: Any = None) -> Failure:
    """The :class:`Failure` for *error* at *path* in the step *what*: DN's
    sentence naming the step and the place, then the system's reason.  A
    write the disk had no room for is DN's *Disk full*.  No step (a
    ``stat``, an archive's finish): :func:`error_message`'s ``name: reason``."""
    if what is None or what not in _STEP_TEXT:
        return Failure(shown(path), error_message(error))
    if what == "write" and error.errno in (errno.ENOSPC, errno.EDQUOT):
        what = "full"
    return Failure(shown(path), _STEP_TEXT[what], {
        "path": str(shown(path)), "to": "" if to is None else str(shown(to)),
        "reason": error.strerror or str(error),
    })


def _drive_name(dest: Location) -> str:
    """*dest*'s file system, as DN named the drive: the mount point on the
    disk, the server's root anywhere else."""
    dest = Location.of(dest)
    if dest.is_local:
        from navigator.lib.file_ops.filefind import mount_point

        return str(mount_point(dest.parent.local))
    root = dest
    while not root.is_root:
        root = root.parent
    return str(shown(root))


def _remove_quietly(location: Location, drive: Any = None) -> None:
    try:
        (drive or drive_of(location)).unlink(location)
    except OSError:
        pass


def _read_umask() -> int:
    mask = os.umask(0)
    os.umask(mask)
    return mask


#: Read once, at import, which is on the loop's thread: ``os.umask`` can only
#: be read by setting it, and setting it from the worker would race every
#: other thread creating a file.
_UMASK = _read_umask()


__all__ = [
    "APPEND", "ASK", "CHECK_FREE", "CopyJob", "CopyRequest", "CreateDirectory", "Destination",
    "AS_ROOT", "Elevated", "FOLLOW_LINKS", "Failure", "MOVE", "NOTE_DELETING", "NOTE_EXISTS", "NOTE_OLDER", "NoRoom", "OVERWRITE", "Overwrite", "OverwriteAnswer",
    "POLL", "PRESERVE", "REFRESH", "SKIP", "Stopped", "apply_mask", "resolve_target", "run", "shown",
    "in_place_name", "step_failure", "stream", "target_location",
]
