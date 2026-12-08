"""The httpindex plugin's tests: run from Navigator's repository root (``pytest plugins/httpindex/tests``)
or from ``plugins/httpindex``.  A real HTTP server on 127.0.0.1 serves a temporary directory: Python's own
``http.server``, taught ranges and (when asked) a password."""

from __future__ import annotations

import base64
import os
import sys
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_httpindex"
DATA = Path(__file__).resolve().parent / "data"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


class Handler(SimpleHTTPRequestHandler):
    """``http.server``'s, with ``Range`` and an optional password."""

    #: (user, password) the server asks for, or None.
    login: tuple[str, str] | None = None
    ranges = True
    seen: list[str] = []

    def log_message(self, *args) -> None:
        pass

    def _allowed(self) -> bool:
        Handler.seen.append(f"{self.command} {self.path} {self.headers.get('Range', '')}".strip())
        if self.login is None:
            return True
        token = base64.b64encode(":".join(self.login).encode()).decode()
        if self.headers.get("Authorization") == f"Basic {token}":
            return True
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="test"')
        self.send_header("Content-Length", "0")
        self.end_headers()
        return False

    def do_HEAD(self) -> None:
        if self._allowed():
            super().do_HEAD()

    def end_headers(self) -> None:
        if self.ranges:
            self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def do_GET(self) -> None:
        if not self._allowed():
            return
        wanted = self.headers.get("Range", "")
        path = Path(self.translate_path(self.path))
        if self.ranges and wanted.startswith("bytes=") and path.is_file():
            data = path.read_bytes()
            first, _, last = wanted[6:].partition("-")
            start, end = int(first), min(int(last or len(data) - 1), len(data) - 1)
            if start >= len(data):
                self.send_response(416)
                self.send_header("Content-Range", f"bytes */{len(data)}")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return
            self.send_response(206)
            self.send_header("Content-Range", f"bytes {start}-{end}/{len(data)}")
            self.send_header("Content-Length", str(end - start + 1))
            self.send_header("Content-Type", "application/octet-stream")
            self.end_headers()
            self.wfile.write(data[start:end + 1])
            return
        super().do_GET()


@pytest.fixture
def served(tmp_path):
    """A directory with files and a subdirectory, served; yields (root, port)."""
    root = tmp_path / "www"
    (root / "pub" / "releases").mkdir(parents=True)
    (root / "pub" / "readme.txt").write_text("hello from the server\n")
    (root / "pub" / "with space.txt").write_text("spaced\n")
    (root / "pub" / "data.bin").write_bytes(bytes(range(256)) * 40)
    (root / "pub" / ".hidden").write_text("x")
    (root / "pub" / "releases" / "v1.txt").write_text("one\n")
    Handler.login, Handler.ranges, Handler.seen = None, True, []
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory=os.fspath(root)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield root, server.server_address[1]
    finally:
        server.shutdown()
        server.server_close()
