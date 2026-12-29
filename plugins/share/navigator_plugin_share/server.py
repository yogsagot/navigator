"""A temporary web share: the files chosen, offered over HTTP on the local
network until it is stopped.

* Every address holds a random token (``secrets.token_urlsafe``): one
  without it -- or with another -- is a plain 404, saying nothing.
* What can be fetched is fixed when the share starts: each file chosen, and
  each directory chosen as a zip of what is under it (links that lead out of
  it are left out), and all of it as one zip.  Nothing else on the disk.
* Uploading is off unless asked for: then a file sent (``PUT``) lands in the
  directory given, under its base name (numbered when taken), no bigger than
  the limit, written to a ``.part`` file and moved into place once whole --
  after *ask* (the ``file.write`` hook, from this thread) let it.

The server runs on a thread of its own (:class:`Share`); nothing here
touches the loop but the *ask* and *told* functions it is given.
"""

from __future__ import annotations

import hmac
import html
import os
import secrets
import socket
import socketserver
import threading
import zipfile
from collections.abc import Callable
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote

CHUNK = 1 << 16


def lan_address() -> str:
    """This computer's address on the local network (the one a packet out would leave from; nothing is
    sent), else ``127.0.0.1``."""
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        probe.connect(("192.0.2.1", 9))
        return probe.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe.close()


def safe_name(name: str) -> str:
    """A name sent with an upload as a base name, or "" for one that is none."""
    base = name.replace("\\", "/").rsplit("/", 1)[-1].strip()
    if base in ("", ".", "..") or "\0" in base or base.startswith(".part"):
        return ""
    return base


def free_path(directory: Path, name: str) -> Path:
    path = directory / name
    stem, dot, ext = name.rpartition(".")
    stem, ext = (stem, "." + ext) if dot and stem else (name, "")
    number = 1
    while path.exists():
        number += 1
        path = directory / f"{stem} ({number}){ext}"
    return path


@dataclass
class Counters:
    downloads: int = 0
    uploads: int = 0
    last: str = ""


@dataclass
class ShareSpec:
    """What is shared: the files and directories chosen, and where uploads go (None: no uploads)."""

    items: list[Path]
    upload_to: Path | None = None
    max_upload: int = 2 << 30
    ask: Callable[[Path], str] | None = None
    told: Callable[[Path], None] | None = None
    counters: Counters = field(default_factory=Counters)


class _Writer:
    """``zipfile``'s writer over the socket: unseekable, so it writes data descriptors."""

    def __init__(self, out: Any) -> None:
        self.out, self.offset = out, 0

    def write(self, data: bytes) -> int:
        self.out.write(data)
        self.offset += len(data)
        return len(data)

    def tell(self) -> int:
        return self.offset

    def flush(self) -> None:
        self.out.flush()


def _zip(items: list[Path], out: Any) -> None:
    with zipfile.ZipFile(_Writer(out), "w", zipfile.ZIP_DEFLATED, allowZip64=True) as archive:
        for item in items:
            if item.is_dir():
                root = item.resolve()
                for directory, names, files in os.walk(item):
                    for name in sorted(files):
                        path = Path(directory) / name
                        real = path.resolve()
                        if not real.is_relative_to(root) or not real.is_file():
                            continue  # a link out of the directory, or not a file: left out
                        archive.write(real, str(path.relative_to(item.parent)))
            elif item.is_file():
                archive.write(item, item.name)


class _Handler(BaseHTTPRequestHandler):
    server: "_Server"
    server_version = "Navigator-share"
    sys_version = ""

    def log_message(self, *args: Any) -> None:
        pass

    def _route(self) -> list[str] | None:
        parts = self.path.split("?", 1)[0].split("/")
        if len(parts) < 2 or not hmac.compare_digest(parts[1].encode(), self.server.token.encode()):
            return None
        return [unquote(part) for part in parts[2:]]

    def _nothing(self) -> None:
        self.send_response(404)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        route = self._route()
        spec = self.server.spec
        if route is None:
            return self._nothing()
        if route in ([], [""]):
            return self._page()
        if route[0] == "f" and len(route) >= 2 and route[1].isdigit():
            index = int(route[1])
            if index < len(spec.items):
                item = spec.items[index]
                return self._zip_of([item], item.name + ".zip") if item.is_dir() else self._file(item)
        if route == ["all.zip"]:
            return self._zip_of(spec.items, "shared.zip")
        return self._nothing()

    def _disposition(self, name: str) -> str:
        return f"attachment; filename*=UTF-8''{quote(name)}"

    def _file(self, path: Path) -> None:
        try:
            stream = open(path, "rb")
            size = os.fstat(stream.fileno()).st_size
        except OSError:
            return self._nothing()
        with stream:
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(size))
            self.send_header("Content-Disposition", self._disposition(path.name))
            self.end_headers()
            while chunk := stream.read(CHUNK):
                self.wfile.write(chunk)
        self._count(path.name)

    def _zip_of(self, items: list[Path], name: str) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/zip")
        self.send_header("Content-Disposition", self._disposition(name))
        self.end_headers()
        _zip(items, self.wfile)
        self._count(name)

    def _count(self, name: str) -> None:
        counters = self.server.spec.counters
        counters.downloads += 1
        counters.last = name

    def _page(self) -> None:
        spec = self.server.spec
        token = self.server.token
        rows = []
        for index, item in enumerate(spec.items):
            label = item.name + ("/ (zip)" if item.is_dir() else "")
            rows.append(f'<li><a href="/{token}/f/{index}/{quote(item.name)}">{html.escape(label)}</a></li>')
        if len(spec.items) > 1:
            rows.append(f'<li><a href="/{token}/all.zip">{html.escape("Everything, as one zip")}</a></li>')
        upload = ""
        if spec.upload_to is not None:
            upload = (
                '<h2>Send files here</h2><input type="file" id="files" multiple> <button id="send">Send</button>'
                '<p id="said"></p><script>'
                'document.getElementById("send").onclick=async()=>{'
                'const said=document.getElementById("said");'
                'for(const f of document.getElementById("files").files){'
                f'const r=await fetch("/{token}/upload/"+encodeURIComponent(f.name),{{method:"PUT",body:f}});'
                'said.textContent+=(r.ok?"Sent ":"Not sent ")+f.name+". ";}}'
                '</script>')
        body = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
                f'<title>Navigator share</title><h1>Shared files</h1><ul>{"".join(rows)}</ul>{upload}').encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_PUT(self) -> None:
        route = self._route()
        spec = self.server.spec
        if route is None or len(route) != 2 or route[0] != "upload" or spec.upload_to is None:
            return self._nothing()
        name = safe_name(route[1])
        try:
            size = int(self.headers.get("Content-Length", "-1"))
        except ValueError:
            size = -1
        if not name or size < 0:
            return self._answer(400)
        if size > spec.max_upload:
            return self._answer(413)
        target = free_path(spec.upload_to, name)
        refusal = spec.ask(target) if spec.ask is not None else ""
        if refusal:
            return self._answer(403)
        part = spec.upload_to / f".part-{secrets.token_hex(6)}"
        try:
            with open(part, "xb") as stream:
                left = size
                while left > 0:
                    chunk = self.rfile.read(min(CHUNK, left))
                    if not chunk:
                        raise OSError("the upload ended early")
                    stream.write(chunk)
                    left -= len(chunk)
            os.replace(part, target)
        except OSError:
            try:
                part.unlink()
            except OSError:
                pass
            return self._answer(500)
        spec.counters.uploads += 1
        spec.counters.last = target.name
        if spec.told is not None:
            spec.told(target)
        self._answer(201)

    def _answer(self, status: int) -> None:
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()


class _Server(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address: tuple[str, int], spec: ShareSpec, token: str) -> None:
        super().__init__(address, _Handler)
        self.spec = spec
        self.token = token

    def server_bind(self) -> None:
        # HTTPServer's asks socket.getfqdn() for server_name, a reverse lookup
        # that takes seconds on macOS (and anywhere DNS is slow); only CGI reads it.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = str(self.server_address[0]), int(self.server_address[1])


class Share:
    """A share started: its address, and :meth:`stop`."""

    def __init__(self, spec: ShareSpec, *, host: str | None = None, port: int = 0) -> None:
        # 72 random bits: plenty for a share that lasts minutes, and short enough to keep the address
        # within the smallest QR code an 80x25 screen holds (version 3).
        self.token = secrets.token_urlsafe(9)
        self.host = host or lan_address()
        self._server = _Server((self.host, port), spec, self.token)
        self.port = self._server.server_address[1]
        self.spec = spec
        self._thread = threading.Thread(target=self._server.serve_forever, name="plugin-share", daemon=True)
        self._thread.start()

    @property
    def url(self) -> str:
        host = f"[{self.host}]" if ":" in self.host else self.host
        return f"http://{host}:{self.port}/{self.token}/"

    def stop(self) -> None:
        """No more requests: the server shut and its socket closed (blocks until a request in hand ends)."""
        self._server.shutdown()
        self._server.server_close()
