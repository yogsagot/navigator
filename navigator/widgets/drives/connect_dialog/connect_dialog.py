"""What OK answers: a :class:`ConnectRequest`, or None for an empty host."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from navkit.i18n import tr

from navml.widgets.dialog.dialog import Dialog


@dataclass
class ConnectRequest:
    """Where to connect, and whether to keep it as a profile."""

    scheme: str
    host: str
    user: str = ""
    port: int = 0
    path: str = ""
    name: str = ""
    keep: bool = False
    #: SSH's: Remote shell's own ``ssh`` words, from the link manager.
    options: str = ""
    #: SSH's: the port forwards, one a line (:mod:`navigator.lib.drives.forwards`).
    forwards: str = ""
    #: SSH's *Copy key*: not a connection but the public key (a ``.pub``
    #: path) ``ssh-copy-id`` is to put on the server -- made first, with
    #: *generate_key* (``ssh-keygen``).
    copy_key: str = ""
    generate_key: bool = False
    #: rclone's *Configure...*: not a connection but ``rclone config`` to run.
    configure: bool = False


def split_host(text: str) -> tuple[str, str, int]:
    """``user@host:port`` -- either end left out -- as its three parts."""
    user, _, rest = text.strip().rpartition("@")
    host, port = rest, 0
    if rest.startswith("["):
        bracket = rest.find("]")
        host, after = rest[1:bracket], rest[bracket + 1:]
        if after.startswith(":") and after[1:].isdigit():
            port = int(after[1:])
    elif rest.count(":") == 1:
        head, _, tail = rest.partition(":")
        if tail.isdigit():
            host, port = head, int(tail)
    return user, host, port


def titles(scheme: str) -> tuple[str, str]:
    """The box's title for *scheme*, connecting and editing: always the
    protocol, never in doubt."""
    family = "ftp" if scheme in ("ftp", "ftps") else scheme
    return {
        "sftp": (tr("SSH link (SFTP)"), tr("Edit SSH link (SFTP)")),
        "ftp": (tr("FTP link"), tr("Edit FTP link")),
        "smb": (tr("SMB link (Windows share)"), tr("Edit SMB link (Windows share)")),
        "docker": (tr("Docker container"), tr("Edit Docker container link")),
        "podman": (tr("Podman container"), tr("Edit Podman container link")),
        "adb": (tr("Android device (adb)"), tr("Edit Android device link (adb)")),
        "rclone": (tr("rclone remote"), tr("Edit rclone remote link")),
    }.get(family) or _plugin_titles(scheme) or _desktop_titles(scheme)


def _plugin_titles(scheme: str) -> tuple[str, str] | None:
    """A plugin's protocol's titles (``sessions.register_scheme``): its name,
    connecting and editing alike -- the TLS box's scheme's for its *plain*
    one (``s3+http`` is S3's); None for any other scheme."""
    from navigator.lib.drives.sessions import SCHEMES, form_entry, protocol_name

    if scheme not in SCHEMES:
        return None
    entry = form_entry(scheme)
    if entry is not None:
        scheme = entry.scheme
    title = tr("{protocol} link").format(protocol=protocol_name(scheme))
    return title, title


def _desktop_titles(scheme: str) -> tuple[str, str]:
    """A GVfs or KIO scheme's titles: the menu's name, and the protocol's."""
    from navigator.lib.drives.sessions import protocol_name

    protocol = protocol_name(scheme)
    return (tr("GVfs/KIO link ({protocol})").format(protocol=protocol),
            tr("Edit GVfs/KIO link ({protocol})").format(protocol=protocol))


class ConnectDialog(Dialog):
    """Utilities > *SSH link*, *FTP link*, *SMB link*: a server to connect to."""

    def __init__(self, request: ConnectRequest | None = None, *, missing: str | None = None,
                 recent: list[Any] = (), editing: bool = False, scheme: str = "sftp", **kwargs: Any) -> None:
        """*request* fills the lines in (a profile being opened again);
        *missing* says why SFTP cannot be used, and OK then does nothing.
        *recent* are the connections made before
        (:func:`navigator.lib.drives.recent.recent`), newest first: the Host
        line's list, each filling host, login, port and directory at once.

        *editing* is F2 on a profile in the *Link* list: the same lines, kept
        under the name and nothing connected -- so *Keep* is not asked, and
        OK needs a name.  *scheme* is the protocol, a *request*'s if given:
        FTP's box has *Encrypt with TLS*, SMB's directory starts with the share,
        and a plugin's protocol reads as its ``sessions.LinkForm`` says (S3's
        endpoint, access key, bucket and HTTPS)."""
        super().__init__(**kwargs)
        self.editing = editing
        if request is not None:
            scheme = request.scheme
        self.scheme = scheme
        connect_title, edit_title = titles(scheme)
        self.title = edit_title if editing else connect_title
        if editing:
            self.keep.visible = False
        if scheme in ("ftp", "ftps"):
            self.secure.visible = True
            self.secure.value = 1 if scheme == "ftps" else 0
        if scheme == "smb":
            self.directory.label_text = tr("~S~hare/dir")
        from navigator.lib.drives.sessions import form_entry

        added = form_entry(scheme)
        #: A plugin's protocol's ``sessions.LinkForm``, or None; and its scheme with the TLS box ticked.
        self.form = form = added.form if added is not None else None
        self._ticked = added.scheme if added is not None else scheme
        if form is not None:
            lines = {"host": self.host, "user": self.user, "port": self.port, "directory": self.directory}
            labels = form.labels if form.box_labels is None else form.box_labels
            for name, caption in labels.items():
                lines[name].label_text = caption
            for name in form.hidden:
                lines[name].visible = False
            if form.plain:
                self.secure.items = [form.box_tls or form.tls or tr("Encr~y~pt with TLS")]
                self.secure.visible = True
                self.secure.value = 0 if scheme == form.plain else 1
            if request is None:
                self.host.value = form.start
        if scheme in ("docker", "podman"):
            # A container's name and ``exec -u``'s user; no port.
            self.host.label_text = tr("~C~ontainer")
            self.user.label_text = tr("~U~ser")
            self.port.visible = False
        if scheme == "adb":
            # The device's serial; a networked one's port.  No user.
            self.host.label_text = tr("~S~erial")
            self.user.visible = False
        if scheme == "rclone":
            # The remote's name, as rclone config set it up; no user or port.
            self.host.label_text = tr("~R~emote")
            self.user.visible = False
            self.port.visible = False
        self._recent = list(recent)
        self.host.choices = [link.text() for link in self._recent]
        # The list's choice fills the one line it drops from; a connection is
        # every line, so the button's ``choose`` is this dialog's.
        self.host.history.choose = self._choose_recent
        if request is not None:
            self.host.value = request.host
            self.user.value = request.user
            self.port.value = str(request.port) if request.port else ""
            self.directory.value = request.path
            self.label.value = request.name
            self.keep.value = 1 if request.keep else 0
        self._missing = missing
        self.missing.text = missing or ""

    def _choose_recent(self, text: str) -> None:
        link = next((each for each in self._recent if each.text() == text), None)
        if link is None:
            return
        self.host.value = link.host
        self.user.value = link.user
        self.port.value = str(link.port) if link.port else ""
        self.directory.value = link.path
        if self.secure.visible:
            plain = self.form.plain if self.form is not None else "ftp"
            self.secure.value = 0 if link.scheme == plain else 1
        self.host.entry.select_all()
        self.host.entry.focus()

    def accept(self) -> ConnectRequest | None:
        if self._missing:
            return None
        user, host, port = split_host(self.host.value)
        if self.scheme == "rclone":
            # A remote's name is all of the line: it may hold an @.
            user, host, port = "", self.host.value.strip(), 0
        if not host:
            return None
        typed_port = self.port.value.strip()
        if typed_port.isdigit() and self.scheme != "rclone":
            port = int(typed_port)
        name = self.label.value.strip()
        keep = bool(self.keep.value & 1) or self.editing
        if self.editing and not name:
            name = host
        scheme = self.scheme
        if scheme in ("ftp", "ftps"):
            scheme = "ftps" if self.secure.value & 1 else "ftp"
        form = self.form
        if form is not None and form.plain:
            scheme = self._ticked if self.secure.value & 1 else form.plain
        directory = self.directory.value.strip()
        rooted = scheme == "smb" or (form is not None and form.rooted)
        if rooted and directory and not directory.startswith("/"):
            directory = "/" + directory  # the share, the bucket, is the first name
        return ConnectRequest(
            scheme, host, self.user.value.strip() or user, port, directory,
            name or (host if keep else ""), keep,
        )
