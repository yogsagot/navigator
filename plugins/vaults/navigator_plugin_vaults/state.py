"""The vaults this plugin opened, kept in a file of its cache so a session that ended without locking
them (killed) can be tidied at the next start."""

from __future__ import annotations

import json
import threading
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Opened:
    kind: str
    cipher: str
    point: str


class State:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._lock = threading.Lock()

    def read(self) -> list[Opened]:
        try:
            return [Opened(**each) for each in json.loads(self.path.read_text())]
        except (OSError, ValueError, TypeError):
            return []

    def _write(self, opened: list[Opened]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps([asdict(each) for each in opened]))

    def add(self, entry: Opened) -> None:
        with self._lock:
            opened = [each for each in self.read() if each.point != entry.point]
            self._write([*opened, entry])

    def remove(self, point: str) -> None:
        with self._lock:
            self._write([each for each in self.read() if each.point != point])
