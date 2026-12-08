"""The snapshots plugin's tests: run from Navigator's repository root (``pytest plugins/snapshots/tests``)
or from ``plugins/snapshots``.  Snapshots are trees under ``tmp_path``, and the mounts a mountinfo text
naming them, handed to ``discover.find`` (or put in place of ``/proc/self/mountinfo``)."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_snapshots"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


def line(number: int, root: str, point: Path | str, fstype: str, source: str = "/dev/sda1", device: str = "0:40") -> str:
    """One mountinfo line."""
    escaped = str(point).replace(" ", "\\040")
    return f"{number} 1 {device} {root} {escaped} rw,relatime shared:1 - {fstype} {source} rw"


def snapper_snapshot(mount: Path, number: int, date: str, description: str, files: dict[str, str]) -> None:
    base = mount / ".snapshots" / str(number)
    (base / "snapshot").mkdir(parents=True)
    (base / "info.xml").write_text(f"<?xml version=\"1.0\"?><snapshot><type>single</type><num>{number}</num>"
                                   f"<date>{date}</date><description>{description}</description></snapshot>")
    for name, text in files.items():
        path = base / "snapshot" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
