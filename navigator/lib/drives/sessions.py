"""Connections to other drives: opening one, and what happens when it ends.

DN's Navigator Link had one cable and one PC on the other end of it; here a
connection is per :class:`~navigator.lib.drives.location.Site`, and
:data:`SESSIONS` keeps them.  :meth:`SessionManager.connect` opens one --
blocking, so a thread runs it -- and mounts its drive, so that
:func:`~navigator.lib.drives.drive_of` finds it; when it cannot go on
without the user it raises what it needs (:class:`NeedPassword`,
:class:`NeedPassphrase`, :class:`UnknownHostKey`), and the caller asks on
the loop and tries again with the :class:`Answers`.

**Closing is DN's** ``cmCloseLinked``: every listener hears the site and why
(``"closed"`` or ``"lost"``), and the shell sends each panel that was on it
back to the disk.  Listeners are called on whatever thread closed it.

Which protocol a scheme is, is :data:`SCHEMES`' business: each names the
module that speaks it, imported only when a connection is made, so a
missing optional package (``navigator-fm[sftp]``) costs nothing until then
and says so through :func:`available`.
"""

from __future__ import annotations

import asyncio
import importlib
import re
import threading
import time
import weakref
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from navkit.hooks import HOOKS
from navkit.i18n import tr
from navigator.lib.plugins import hooks as _hooks  # noqa: F401 -- declares drive.connected, drive.lost
from navigator.lib.drives import Drive, DriveGone, mount, mounted, unmount
from navigator.lib.drives.location import Site

#: The schemes a connection can be made to, and the module that makes it.
#: Each module has ``available() -> str | None`` (why not, or None) and
#: ``connect(site, answers) -> Drive``.
SCHEMES: dict[str, str] = {
    "sftp": "navigator.lib.drives.sftp",
}

#: The module of every scheme GVfs reaches (:data:`navigator.lib.system.gio.GVFS_SCHEMES`):
#: not in :data:`SCHEMES`, which are Navigator's own, but found by
#: :func:`module_name` all the same.
GVFS = "navigator.lib.drives.gvfs"
#: The module of every scheme KIO reaches (:data:`navigator.lib.system.kio.KIO_SCHEMES`),
#: where the desktop's plumbing is KDE's.
KIO = "navigator.lib.drives.kio"

#: What a menu says beside a scheme that is not there: the extra to install.
EXTRA_HINT: dict[str, str] = {
    "sftp": "navigator-fm[sftp]",
}

#: What each scheme is called wherever a connection is named -- the menu, the
#: boxes, the panel's title -- so it is never in doubt what is on the wire.
#: The *sign* is DN's archive and link drives' ``GetSign`` (``ZIP:``,
#: ``LINK:``), in front of the place in a panel's title.  Proper names, not
#: translated.
PROTOCOLS: dict[str, tuple[str, str]] = {
    "sftp": ("SFTP", "SFTP (SSH)"),
    # GVfs's (navigator.lib.drives.gvfs).
    "mtp": ("MTP", "MTP (phone or player)"),
    "gphoto2": ("PTP", "PTP (camera)"),
    "afc": ("AFC", "AFC (iPhone, iPad)"),
    "dav": ("DAV", "WebDAV"),
    "davs": ("DAVS", "WebDAV over TLS"),
    "afp": ("AFP", "AFP (Apple share)"),
    "nfs": ("NFS", "NFS"),
    "google-drive": ("GDRIVE", "Google Drive"),
    "onedrive": ("ONEDRIVE", "OneDrive"),
    "cdda": ("CDDA", "Audio CD"),
    # KIO's (navigator.lib.drives.kio), beside the ones it shares with GVfs.
    "webdav": ("DAV", "WebDAV"),
    "webdavs": ("DAVS", "WebDAV over TLS"),
    "fish": ("FISH", "FISH (files over SSH)"),
    "gdrive": ("GDRIVE", "Google Drive"),
    "kdeconnect": ("KDECONNECT", "KDE Connect"),
}


@dataclass(frozen=True)
class LinkForm:
    """How the generic link manager and connect box read a plugin's
    protocol's lines (``register_scheme(form=)``), where they differ from
    host, login, port and directory.

    *plain* is the scheme the *Encrypt with TLS* box gives unticked -- the
    registered scheme is the ticked one -- registered by the plugin too
    (``s3`` and ``s3+http``); *tls* that box's caption.  *rooted*: the first
    name of the directory is the share or the bucket, so a typed one gets
    its leading ``/``.  *labels* caption the link manager's lines
    (``"host"``, ``"user"``, ``"port"``, ``"directory"``); *box_labels* and
    *box_tls* the connect box's (F2 on a saved link), where other captions
    hold other hotkeys -- the manager's when not given.  *hidden* names the
    lines the protocol has no use for, and *tooltips* say what a line
    (``"directory"``...) takes.  *start* is the host a new connection starts
    from (S3's AWS endpoint).  *password* -- ``password(who, wrong) -> str``
    -- words the question when the connection asks for its password (S3's:
    the secret key).

    *title* and *edit_title* are the boxes' titles (else ``"{protocol}
    link"``).  A live protocol's (``register_scheme(live=)``) list says
    *live_heading* above what is there now (else *Running*) and
    *live_empty* when nothing is; *missing_host* is what an empty host line
    is told.  *shell_title* -- ``shell_title(site) -> str`` -- titles its
    Remote shell's window (``docker exec web``).

    *plain_first*: a new connection starts with the TLS box unticked (FTP's;
    S3's starts ticked).  *whole_host*: the host line is the name entire --
    no ``user@`` nor ``:port`` taken out of it, and no port (an rclone
    remote's name may hold an ``@``).  *button* -- ``(caption, tooltip)`` --
    shows a button in the link manager, which closes the box asking for
    *pressed* -- ``pressed(shell)`` -- to be run (rclone's *Configure...*
    runs ``rclone config`` in a window)."""

    plain: str = ""
    tls: str = ""
    rooted: bool = False
    labels: dict[str, str] = field(default_factory=dict)
    box_labels: dict[str, str] | None = None
    box_tls: str = ""
    hidden: tuple[str, ...] = ()
    start: str = ""
    password: Callable[[str, bool], str] | None = None
    tooltips: dict[str, str] = field(default_factory=dict)
    title: str = ""
    edit_title: str = ""
    live_heading: str = ""
    live_empty: str = ""
    missing_host: str = ""
    shell_title: Callable[[Site], str] | None = None
    plain_first: bool = False
    whole_host: bool = False
    button: tuple[str, str] | None = None
    pressed: Callable[[Any], Any] | None = None


@dataclass(frozen=True)
class LinkEntry:
    """A plugin's protocol where Navigator lists its own (:func:`register_scheme`):
    a *New ... link* in the Alt+F1 box's *Link* and an item in Utilities >
    *Link*, both called *caption* (with its ``~hotkey~``, translated by the
    plugin), for *scheme*.

    What choosing it does: ``connect(shell, panel)`` -- an ``async def`` that
    asks what it needs, connects through ``shell.go_remote(panel,
    Location(...))`` and answers whether the panel got there -- or, without
    one, the generic link manager *manager* gave the scheme.  *edit* -- ``async
    edit(app, entry | None) -> profiles.Entry | None`` -- is the plugin's own
    box for a saved link (Saved links' *Add* and *Edit*, F2 in the Alt+F1
    box); without one the generic box is.  *shell* -- ``shell(location) ->
    argv`` -- makes Utilities > *Remote shell* list it too, the place picked in
    its link manager.  *closes* -- ``closes(exit_code) -> bool`` -- says whether
    that shell's window closes when its program exits with *exit_code*
    (without it: unless 255, ``ssh``'s own failure).  *live* -- ``live() ->
    [(caption, profiles.Entry)]``, on a thread -- lists under the link
    manager's saved links what is there to connect to now (Docker's running
    containers are listed so), again on Ctrl+R.  *form* (:class:`LinkForm`)
    is how the generic boxes read its lines."""

    scheme: str
    caption: str
    connect: Callable[..., Any] | None = None
    owner: str = ""
    edit: Callable[..., Any] | None = None
    shell: Callable[[Any], list[str]] | None = None
    manager: bool = False
    closes: Callable[[int], bool] | None = None
    live: Callable[[], list[Any]] | None = None
    form: LinkForm | None = None


#: The plugins' protocols where Navigator lists its own, in the order registered.
LINK_ENTRIES: list[LinkEntry] = []


def register_scheme(scheme: str, module: str, *, sign: str = "", name: str = "", hint: str = "",
                    as_written: bool = False, caption: str = "",
                    connect: Callable[..., Any] | None = None, owner: str = "",
                    edit: Callable[..., Any] | None = None, shell: Callable[[Any], list[str]] | None = None,
                    manager: bool = False, closes: Callable[[int], bool] | None = None,
                    live: Callable[[], list[Any]] | None = None, form: LinkForm | None = None) -> None:
    """Make *scheme* a connection: ``scheme://...`` places go to *module*
    (a module name, importable: ``available() -> str | None`` and ``connect(site,
    answers) -> Drive``, as :data:`SCHEMES` says), named *name* in boxes and
    *sign* in a panel's title; *hint* is what to install when ``available()``
    says no.  *as_written*: the host is a name, kept in its case and
    percent-encoded (``location.AS_WRITTEN``).

    With a *caption* it is listed where Navigator's protocols are
    (:class:`LinkEntry`): it needs its own *connect* or *manager* -- a link
    manager of Navigator's, generic (host, login, port, directory), whose
    saved links are the scheme's -- and may give *edit* and, with *manager*,
    *shell*, and *form*, how the generic boxes read its lines (:class:`LinkForm`).
    ``ValueError`` for a scheme that is not one, one that is spoken
    already (Navigator's, GVfs's, KIO's, the Trash's), or a link entry
    missing what it needs.  Undone by :func:`unregister_scheme`."""
    from navigator.lib.drives import location
    from navigator.lib.system.gio import GVFS_SCHEMES
    from navigator.lib.system.kio import KIO_SCHEMES

    if not re.fullmatch(r"[a-z][a-z0-9+.-]*", scheme):
        raise ValueError(f"{scheme!r} is not a URL scheme")
    if scheme in SCHEMES or scheme in GVFS_SCHEMES or scheme in KIO_SCHEMES or scheme in ("trash", "file", "arc"):
        raise ValueError(f"{scheme}:// is spoken already")
    if caption and connect is None and not manager:
        raise ValueError("a link entry needs a connect function or a link manager")
    if not caption and (connect is not None or edit is not None or shell is not None or manager
                        or closes is not None or live is not None):
        raise ValueError("a link entry needs a caption")
    if shell is not None and not manager:
        raise ValueError("a remote shell needs the link manager to pick the place in")
    if closes is not None and shell is None:
        raise ValueError("closes is for a remote shell's window: give shell too")
    if live is not None and not manager:
        raise ValueError("a live list is the link manager's: give manager=True too")
    if form is not None and not manager:
        raise ValueError("a form is the link manager's: give manager=True too")
    for function, what in ((connect, "connect"), (edit, "edit")):
        if function is not None and not asyncio.iscoroutinefunction(function):
            raise TypeError(f"{what} for {scheme}:// must be `async def`")
    SCHEMES[scheme] = module
    PROTOCOLS[scheme] = (sign or scheme.upper(), name or sign or scheme.upper())
    if hint:
        EXTRA_HINT[scheme] = hint
    if as_written:
        location.AS_WRITTEN.add(scheme)
    if caption:
        LINK_ENTRIES.append(LinkEntry(scheme, caption, connect, owner, edit, shell, manager, closes, live, form))
    if manager:
        from navigator.widgets.drives.link_manager.link_manager import add_family

        add_family(scheme, owner, live=live, form=form)


def unregister_scheme(scheme: str) -> None:
    """*scheme* no longer spoken: its connections closed, its tables cleared."""
    from navigator.lib.drives import location

    if scheme not in SCHEMES:
        return
    for drive in mounted():
        if drive.site.scheme == scheme:
            SESSIONS.close(drive.site)
    for table in (SCHEMES, PROTOCOLS, EXTRA_HINT):
        table.pop(scheme, None)
    location.AS_WRITTEN.discard(scheme)
    if any(entry.scheme == scheme and entry.manager for entry in LINK_ENTRIES):
        from navigator.widgets.drives.link_manager.link_manager import remove_family

        remove_family(scheme)
    LINK_ENTRIES[:] = [entry for entry in LINK_ENTRIES if entry.scheme != scheme]


def link_entry(scheme: str) -> LinkEntry | None:
    """The plugin's *New ... link* for *scheme*, if it has one."""
    return next((entry for entry in LINK_ENTRIES if entry.scheme == scheme), None)


def form_entry(scheme: str) -> LinkEntry | None:
    """The plugin's link entry with a :class:`LinkForm` whose scheme *scheme*
    is -- or whose unencrypted *plain* scheme it is (``s3+http``, S3's)."""
    return next((entry for entry in LINK_ENTRIES
                 if entry.form is not None and scheme in (entry.scheme, entry.form.plain)), None)


def protocol_sign(scheme: str) -> str:
    """``SFTP``: what a panel's title puts in front of the place."""
    return PROTOCOLS.get(scheme, (scheme.upper(), ""))[0]


def protocol_name(scheme: str) -> str:
    """``SFTP (SSH)``: what the boxes call the protocol."""
    sign, name = PROTOCOLS.get(scheme, (scheme.upper(), scheme.upper()))
    return name or sign


#: Each question below has a *hop*: None when the server asked it, or the
#: ``(host, port)`` of the ``ProxyJump`` host on the way that did -- whose
#: answer goes in ``Answers.for_hop``.
Hop = tuple[str, int] | None


class NeedPassword(Exception):
    """The server wants a password, and none that was tried was right."""

    def __init__(self, site: Site, user: str, host: str, *, wrong: bool = False, hop: Hop = None) -> None:
        super().__init__(f"password needed for {user}@{host}")
        self.site, self.user, self.host, self.wrong, self.hop = site, user, host, wrong, hop


class NeedPassphrase(Exception):
    """A private key is locked, and its passphrase was not given (or was wrong)."""

    def __init__(self, key_file: str, *, wrong: bool = False, hop: Hop = None) -> None:
        super().__init__(f"passphrase needed for {key_file}")
        self.key_file, self.wrong, self.hop = key_file, wrong, hop


class UnknownHostKey(Exception):
    """The server's host key is in no ``known_hosts``: accept it, or not."""

    def __init__(self, hostname: str, port: int, key_type: str, fingerprint: str, key: Any,
                 *, hop: Hop = None) -> None:
        super().__init__(f"unknown host key for {hostname}")
        self.hostname, self.port, self.key_type, self.fingerprint, self.key, self.hop = (
            hostname, port, key_type, fingerprint, key, hop)


class HostKeyChanged(OSError):
    """The server's host key is not the one ``known_hosts`` has for it."""


@dataclass
class Answers:
    """What the user said so far, for one connection being made."""

    password: str | None = None
    passphrase: str | None = None
    #: The host key: ``"once"`` for this connection, ``"save"`` into
    #: ``known_hosts`` too, None not asked yet.
    host_key: str | None = None
    #: *Save in keyring* ticked: the password is kept once it has worked.
    save_password: bool = False
    #: Whether the keyring's password has been tried already.
    tried_keyring: bool = False
    #: Where on the drive the connection is being made to: the path of the
    #: location asked for -- SMB's first name in it is the share.
    start: str = ""
    #: What answers a server's own questions mid-login (SSH's
    #: keyboard-interactive: a one-time code, say): called on the connecting
    #: thread with ``(title, instructions, [(prompt, echo), ...])``, it waits
    #: for the user and answers the replies, or None to give up.
    interactive: Any = None
    #: What was said for each ``ProxyJump`` host on the way, by ``(host, port)``.
    hops: dict[tuple[str, int], Answers] = field(default_factory=dict)
    #: SSH's: the port forwards to open over the connection while it is up
    #: (:mod:`navigator.lib.drives.forwards`), the link manager's or the
    #: profile's for the place; None or empty, none.
    forwards: list[Any] | None = None
    #: Why the keyring would not keep the password *Save in keyring* asked to
    #: keep (``credentials.save_password``); ``""`` once kept, or not asked.
    keyring_refused: str = ""

    def for_hop(self, hop: Hop) -> Answers:
        """The answers for *hop* -- these, for None (the server itself)."""
        if hop is None:
            return self
        answers = self.hops.get(hop)
        if answers is None:
            answers = self.hops[hop] = Answers(interactive=self.interactive)
        return answers


def module_name(scheme: str) -> str | None:
    """The module that speaks *scheme*: Navigator's own, else the desktop's
    -- KIO's where its plumbing is KDE's and KIO reaches it, else GVfs's
    for a scheme GVfs reaches, else KIO's for one only KIO does; None for
    one nothing does.  A scheme both reach (``mtp``) goes to the one in use."""
    if scheme in SCHEMES:
        return SCHEMES[scheme]
    from navigator.lib.system import desktop, kio
    from navigator.lib.system.gio import GVFS_SCHEMES

    if scheme in kio.KIO_SCHEMES and (scheme not in GVFS_SCHEMES or desktop.backend() is kio):
        return KIO
    return GVFS if scheme in GVFS_SCHEMES else None


def is_connection(scheme: str) -> bool:
    """Whether a drive on *scheme* is a connection Disconnect (Alt+H) closes."""
    return module_name(scheme) is not None


def scheme_module(scheme: str) -> Any:
    """The drive module that speaks *scheme* (:func:`module_name`), imported;
    :class:`~navigator.lib.drives.base.DriveGone` when none does."""
    name = module_name(scheme)
    if name is None:
        raise DriveGone(scheme, tr("No drive speaks {scheme}://").format(scheme=scheme))
    return importlib.import_module(name)


def available(scheme: str) -> str | None:
    """Why *scheme* cannot be connected to here, or None if it can."""
    name = module_name(scheme)
    if name is None:
        return f"{scheme}:// is not supported"
    try:
        module = importlib.import_module(name)
    except ImportError as error:
        return str(error)
    return module.available()


Listener = Callable[[Site, str], None]


class SessionManager:
    """Every connection open, by site."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._listeners: list[Listener] = []
        #: When each site's drive was last asked anything.
        self._used: dict[Site, float] = {}
        #: Why a connection was lost, by site, until :meth:`reason` hands it out.
        self._reasons: dict[Site, str] = {}

    # -- listening -----------------------------------------------------------------------------

    def add_listener(self, listener: Listener) -> None:
        """*listener* told of each connection closed.  A bound method is held
        weakly: :data:`SESSIONS` outlives every widget, and must not keep one
        -- and the application it is in -- alive (a shell that is never
        unmounted, in a process that runs many)."""
        held: Any = weakref.WeakMethod(listener) if hasattr(listener, "__self__") else (lambda: listener)
        with self._lock:
            self._listeners.append(held)

    def remove_listener(self, listener: Listener) -> None:
        """*listener* no longer told of connections closed; listeners already gone are
        dropped with it."""
        with self._lock:
            self._listeners = [each for each in self._listeners if each() not in (None, listener)]

    def _tell(self, site: Site, why: str) -> None:
        with self._lock:
            listeners = [listener for listener in (each() for each in self._listeners) if listener is not None]
        for listener in listeners:
            try:
                listener(site, why)
            except Exception as error:
                # Logged, never silent -- and the rest still told.
                from navigator.lib.system import errorlog

                errorlog.append(error, f"telling a listener that {site} was {why}")

    # -- connecting ------------------------------------------------------------------------------

    def is_open(self, site: Site) -> bool:
        """Whether a drive on *site* is connected now."""
        return any(drive.site == site for drive in mounted())

    def connect(self, site: Site, answers: Answers | None = None) -> Drive:
        """*site*'s drive, connected now if it is not already.  Blocks."""
        for drive in mounted():
            if drive.site == site:
                return drive
        drive = scheme_module(site.scheme).connect(site, answers or Answers())
        drive.on_lost = lambda: self.close(site, "lost")
        self.touch(site)
        mounted_drive = mount(drive)
        HOOKS.fire("drive.connected", site=site)
        return mounted_drive

    def touch(self, site: Site) -> None:
        """*site* marked as used now, for :meth:`reap`'s idle time."""
        self._used[site] = time.monotonic()

    def close(self, site: Site, why: str = "closed") -> bool:
        """*site*'s connection closed, and everyone told; False if none was open."""
        drive = unmount(site)
        if drive is None:
            return False
        self._used.pop(site, None)
        reason = getattr(drive, "lost_reason", "") if why == "lost" else ""
        if reason:
            self._reasons[site] = reason
        try:
            drive.close()
        except Exception:
            pass
        self._tell(site, why)
        HOOKS.fire("drive.lost", site=site, why=why)
        return True

    def reason(self, site: Site) -> str:
        """Why *site*'s connection was lost, as its drive said (``Drive.lost_reason``),
        once: ``""`` when it did not say."""
        return self._reasons.pop(site, "")

    def close_all(self) -> None:
        """Every connection closed, and everyone told: what quitting does."""
        for drive in mounted():
            self.close(drive.site)

    def reap(self, in_use: set[Site], idle: float) -> list[Site]:
        """The connections nothing uses, idle for *idle* seconds, closed:
        *Communications*' *Close an idle connection after*.  Answers them."""
        if idle <= 0:
            return []
        now = time.monotonic()
        closed = []
        for drive in mounted():
            site = drive.site
            if site in in_use:
                self.touch(site)
                continue
            if now - self._used.get(site, now) >= idle and self.close(site):
                closed.append(site)
        return closed


#: The connections.
SESSIONS = SessionManager()


__all__ = [
    "Answers", "GVFS", "HostKeyChanged", "KIO", "NeedPassphrase", "NeedPassword", "SCHEMES", "SESSIONS",
    "SessionManager", "UnknownHostKey", "available", "is_connection", "module_name", "scheme_module",
]
