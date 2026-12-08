"""A web server's directory listings as a read-only drive: ``http://`` and
``https://`` (``[user@]host[:port]/path``).

A directory is the page its URL with a trailing ``/`` answers, read by
:mod:`.parse`; a file is a URL.  The listing's sizes and times are what the
panel shows, often rounded (``12K``); asking for one file's facts (``stat``:
the viewer, a copy) asks the server with ``HEAD`` for the exact
``Content-Length`` and ``Last-Modified``.  F3 reads a file a piece at a time
with ``Range`` requests where the server takes them, and fetched whole where
it does not; F5 copies out through the copier's ``open_read``.  Nothing can
be written: a listing is not a filesystem.

A server that asks for a password (``401``) gets the one the user gives
(``NeedPassword``, kept in the keyring when asked), sent as HTTP Basic
authentication -- to that server only, never on to where it redirects.  Only
the standard library's ``urllib`` speaks to it.
"""

from __future__ import annotations

import base64
import email.utils
import errno
import http.client
import socket
import ssl
import stat
import threading
import time
import urllib.error
import urllib.request
from pathlib import PurePosixPath
from typing import IO, Any
from urllib.parse import quote

from navkit.i18n import tr

from navigator.lib.drives.base import Child, Drive, DriveGone, FileStat
from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers, NeedPassword

from navigator_plugin_httpindex.parse import Item, parse_listing

DIR_MODE = stat.S_IFDIR | 0o555
FILE_MODE = stat.S_IFREG | 0o444

#: The largest listing page read.
PAGE_LIMIT = 32 << 20
#: How long a listing, and a file's ``HEAD``, are believed before being asked again.
TTL = 30.0
#: Who the requests say they are from: the program, nothing about the user.
USER_AGENT = "Navigator-httpindex/0.1"


def available() -> str | None:
    """Always there: ``urllib`` is the standard library's.  Every drive module answers this."""
    return None


def _opener() -> urllib.request.OpenerDirector:
    """urllib's, redirects followed, certificates checked."""
    return urllib.request.build_opener(urllib.request.HTTPSHandler(context=ssl.create_default_context()))


def _error(number: int, where: Any, message: str | None = None) -> OSError:
    """``OSError`` of *number* -- which Python makes ``FileNotFoundError``, ``NotADirectoryError``...."""
    import os

    return OSError(number, message or os.strerror(number), str(where))


class HttpIndexDrive(Drive):
    """One server's directory listings."""

    #: Read-only: no capability beyond reading.
    capabilities = frozenset()

    def __init__(self, site: Site, *, password: str | None = None) -> None:
        self.site = site
        self.password = password
        self.on_lost: Any = None
        self.server = ""
        self._opener = _opener()
        self._lock = threading.Lock()
        #: Each directory read: when, and its entries by name.
        self._listings: dict[PurePosixPath, tuple[float, dict[str, Item]]] = {}
        #: Each file asked of with HEAD: when, its facts, and whether it takes ranges.
        self._heads: dict[PurePosixPath, tuple[float, FileStat, bool]] = {}

    # -- requests ------------------------------------------------------------------------------

    def url(self, path: PurePosixPath | str, *, directory: bool = False) -> str:
        """The URL of *path* on the server, a directory's ending in ``/``."""
        text = str(path)
        if directory and not text.endswith("/"):
            text += "/"
        host = f"[{self.site.host}]" if ":" in self.site.host else self.site.host
        port = f":{self.site.port}" if self.site.port else ""
        return f"{self.site.scheme}://{host}{port}{quote(text, safe='/')}"

    def request(self, url: str, where: Any, *, method: str = "GET", headers: dict[str, str] | None = None) -> Any:
        """The server's answer to *method* on *url* (open: the caller closes
        it), its failures as ``OSError``: 401 and 403 ``PermissionError``,
        404 ``FileNotFoundError``, no answer at all ``DriveGone``."""
        from navigator.settings import SETTINGS

        asked = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, **(headers or {})})
        if self.password is not None or self.site.user:
            token = base64.b64encode(f"{self.site.user}:{self.password or ''}".encode()).decode("ascii")
            # Unredirected: a redirect elsewhere does not carry the password there.
            asked.add_unredirected_header("Authorization", f"Basic {token}")
        try:
            return self._opener.open(asked, timeout=max(1, SETTINGS.remote.timeout))
        except urllib.error.HTTPError as error:
            error.close()
            reason = f"{error.code} {error.reason}"
            if error.code in (401, 403):
                raise PermissionError(errno.EACCES, reason, str(where)) from error
            if error.code in (404, 410):
                raise FileNotFoundError(errno.ENOENT, reason, str(where)) from error
            raise OSError(errno.EIO, reason, str(where)) from error
        except (urllib.error.URLError, socket.timeout, ConnectionError, http.client.HTTPException) as error:
            reason = getattr(error, "reason", None) or error
            self._lost()
            raise DriveGone(self.site.host, tr("Cannot reach {host}: {reason}").format(host=self.site.host,
                                                                                       reason=reason)) from error

    def _lost(self) -> None:
        lost = self.on_lost
        if lost is not None:
            threading.Thread(target=lost, daemon=True).start()

    # -- names ---------------------------------------------------------------------------------

    def get_dir(self, location: Location) -> str:
        from navigator.lib.drives.sessions import protocol_sign

        return f"{protocol_sign(self.site.scheme)}:{self.site.host}:{location.path}"

    def real_name(self, location: Location) -> str:
        return self.url(location.path)

    # -- listing -------------------------------------------------------------------------------

    def listing(self, location: Location, *, fresh: bool = True) -> dict[str, Item]:
        """The entries of the directory at *location*, read from the server
        unless *fresh* is False and it was read within :data:`TTL`."""
        path = location.path
        if not fresh:
            with self._lock:
                known = self._listings.get(path)
            if known is not None and time.monotonic() - known[0] < TTL:
                return known[1]
        url = self.url(path, directory=True)
        with self.request(url, location) as answer:
            if not self.server:
                self.server = answer.headers.get("Server", "")
            kind = answer.headers.get_content_type()
            if kind not in ("text/html", "application/xhtml+xml"):
                raise _error(errno.ENOTDIR, location, tr("Not a directory listing: {kind}").format(kind=kind))
            data = answer.read(PAGE_LIMIT + 1)
            final = answer.geturl()
            charset = answer.headers.get_content_charset() or "utf-8"
        if len(data) > PAGE_LIMIT:
            raise _error(errno.EFBIG, location, tr("The listing is too big"))
        try:
            page = data.decode(charset, errors="replace")
        except LookupError:
            page = data.decode("utf-8", errors="replace")
        # Read against the URL the server ended at: a redirect may have moved it.
        items = {item.name: item for item in parse_listing(page, final if final.endswith("/") else url)}
        with self._lock:
            self._listings[path] = (time.monotonic(), items)
        return items

    def scan(self, location: Location, show_hidden: bool, sort: str, *, free: bool,
             **options: Any) -> tuple[list, str | None, tuple[int, str] | None]:
        from navigator.lib.appearance import filetypes
        from navigator.lib.drives.listing import DirEntry, order_entries

        mask = options.get("mask", filetypes.ALL_FILES)
        filtered = mask.strip() not in ("", filetypes.ALL_FILES)
        entries = [] if location.is_root else [DirEntry("..", True, 0, DIR_MODE)]
        try:
            items = self.listing(location)
        except DriveGone:
            raise
        except OSError as error:
            return entries, error.strerror or str(error), None
        for item in items.values():
            if not show_hidden and item.name.startswith("."):
                continue
            if filtered and not item.is_dir and not filetypes.in_filter(item.name, mask):
                continue
            entries.append(DirEntry(item.name, item.is_dir, max(item.size, 0), DIR_MODE if item.is_dir else FILE_MODE,
                                    item.mtime))
        order = {key: options[key] for key in ("executables_first", "archives_first", "reverse") if key in options}
        return order_entries(entries, sort, **order), None, None

    def children(self, location: Location) -> list[Child]:
        return [(item.name, self._stat_of(item)) for item in self.listing(location).values()]

    @staticmethod
    def _stat_of(item: Item) -> FileStat:
        if item.is_dir:
            return FileStat(DIR_MODE, 0, item.mtime, item.mtime)
        return FileStat(FILE_MODE, max(item.size, 0), item.mtime, item.mtime)

    # -- one file's facts ------------------------------------------------------------------------

    def head(self, location: Location) -> tuple[FileStat, bool]:
        """A file's exact size and time, and whether the server reads it in
        ranges: asked with ``HEAD``, believed for :data:`TTL`."""
        path = location.path
        with self._lock:
            known = self._heads.get(path)
        if known is not None and time.monotonic() - known[0] < TTL:
            return known[1], known[2]
        try:
            answer = self.request(self.url(path), location, method="HEAD")
        except (PermissionError, FileNotFoundError, DriveGone):
            raise
        except OSError:
            # A server that will not answer HEAD (405, 501): the first byte asked for instead.
            answer = self.request(self.url(path), location, headers={"Range": "bytes=0-0"})
        with answer:
            final = answer.geturl()
            headers = answer.headers
            status = answer.status
        if final.endswith("/") and not str(path).endswith("/"):
            facts, ranges = FileStat(DIR_MODE), False
        else:
            whole = headers.get("Content-Range", "").rpartition("/")[2] if status == 206 else ""
            size = int(whole) if whole.isdigit() else int(headers.get("Content-Length") or 0)
            moment = 0.0
            modified = headers.get("Last-Modified")
            if modified:
                try:
                    moment = email.utils.parsedate_to_datetime(modified).timestamp()
                except (TypeError, ValueError):
                    moment = 0.0
            facts = FileStat(FILE_MODE, size, moment, moment)
            ranges = status == 206 or headers.get("Accept-Ranges", "").lower() == "bytes"
        with self._lock:
            self._heads[path] = (time.monotonic(), facts, ranges)
        return facts, ranges

    def stat(self, location: Location) -> Any:
        if location.is_root:
            return FileStat(DIR_MODE)
        try:
            parent = self.listing(location.parent, fresh=False)
        except DriveGone:
            raise
        except OSError:
            parent = {}
        item = parent.get(location.name)
        if item is not None and item.is_dir:
            return self._stat_of(item)
        if item is None and parent:
            raise _error(errno.ENOENT, location)
        return self.head(location)[0]

    # -- reading ---------------------------------------------------------------------------------

    def open_read(self, location: Location) -> IO[bytes]:
        answer = self.request(self.url(location.path), location)
        if answer.geturl().endswith("/") and not str(location.path).endswith("/"):
            answer.close()
            raise _error(errno.EISDIR, location)
        return answer

    def open_random(self, location: Location) -> Any:
        """Reads anywhere in the file with ``Range`` requests, where the server takes them."""
        _facts, ranges = self.head(location)
        return RangeReader(self, location) if ranges else None

    def describe(self) -> list[tuple[str, str]]:
        return [("Server", self.server)] if self.server else []

    # -- the read-only rest ------------------------------------------------------------------------

    def open_write(self, location: Location, *, append: bool = False, mode: int = 0o666) -> IO[bytes]:
        raise _error(errno.EROFS, location)

    def writable(self, location: Location, st: Any) -> bool:
        return False

    def close(self) -> None:
        with self._lock:
            self._listings.clear()
            self._heads.clear()


class RangeReader:
    """``read_at`` through ``Range: bytes=`` requests: the viewer's way into a file a server holds."""

    def __init__(self, drive: HttpIndexDrive, location: Location) -> None:
        self.drive = drive
        self.location = location
        self.url = drive.url(location.path)

    def read_at(self, offset: int, count: int) -> bytes:
        if count <= 0:
            return b""
        headers = {"Range": f"bytes={offset}-{offset + count - 1}"}
        try:
            answer = self.drive.request(self.url, self.location, headers=headers)
        except OSError as error:
            if "416" in (error.strerror or ""):
                return b""  # past the end
            raise
        with answer:
            if answer.status == 206:
                return answer.read(count)
            # The server sent the whole file after all: what was asked of it.
            data = answer.read(offset + count)
            return data[offset:offset + count]

    def close(self) -> None:
        pass


def connect(site: Site, answers: Answers) -> HttpIndexDrive:
    """*site*'s server, its first listing read to prove it: blocks, and
    raises ``NeedPassword`` when the server wants one."""
    from navigator.lib.drives import credentials

    if site.user and answers.password is None and not answers.tried_keyring:
        answers.tried_keyring = True
        answers.password = credentials.saved_password(site)
    drive = HttpIndexDrive(site, password=answers.password)
    start = Location(site, PurePosixPath(answers.start or "/"))
    try:
        drive.listing(start)
    except PermissionError as error:
        drive.close()
        if "401" not in (error.strerror or ""):
            raise
        if not site.user:
            raise PermissionError(errno.EACCES, tr("{host} asks for a login: give it in the address, "
                                                   "http://login@{host}/").format(host=site.host),
                                  site.host) from error
        raise NeedPassword(site, site.user, site.host, wrong=answers.password is not None) from error
    except OSError as error:
        # A file asked for, or a directory not there: the server answered, which is what connecting proves.
        if error.errno not in (errno.ENOENT, errno.ENOTDIR):
            drive.close()
            raise
    if answers.save_password and answers.password and site.user:
        answers.keyring_refused = credentials.save_password(site, answers.password) or ""
    return drive


__all__ = ["HttpIndexDrive", "RangeReader", "available", "connect"]
