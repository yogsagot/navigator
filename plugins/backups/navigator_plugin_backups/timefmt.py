"""The tools' times read: ISO 8601 with up to nine digits of a second (restic) or none of a zone (borg)."""

from __future__ import annotations

import datetime
import re

_FRACTION = re.compile(r"(\.\d{1,6})\d*")


def seconds(text: str) -> float:
    """*text* as seconds since the epoch; a time without a zone is local, 0 for none."""
    if not text:
        return 0.0
    text = _FRACTION.sub(r"\1", text.strip()).replace("Z", "+00:00")
    try:
        return datetime.datetime.fromisoformat(text).timestamp()
    except ValueError:
        return 0.0
