"""The share plugin's tests: run from Navigator's repository root (``pytest plugins/share/tests``) or from
``plugins/share``.  Shares run on 127.0.0.1 and are fetched with urllib."""

from __future__ import annotations

import sys
import urllib.error
import urllib.request
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_share"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


def fetch(url: str, *, data: bytes | None = None, method: str = "GET") -> tuple[int, bytes]:
    """The status and body of a request; an error status too, not raised."""
    request = urllib.request.Request(url, data=data, method=method)
    try:
        with urllib.request.urlopen(request, timeout=10) as answer:
            return answer.status, answer.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()
