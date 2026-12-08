"""The printable text in a binary, as ``strings`` finds it: runs of at least
a few printable ASCII characters, each with its offset.  Read in chunks on a
thread, stopping when asked."""

from __future__ import annotations

import re
from typing import Any, BinaryIO

CHUNK = 1 << 20
#: The longest string shown; a longer run is cut.
LONGEST = 200
#: How much of a run reaching a chunk's end is held for the next: past it, the run is shown cut.
CARRY_LIMIT = 4096
_PRINTABLE = re.compile(rb"[\x20-\x7e\t]*")


def scan(stream: BinaryIO, size: int, *, shortest: int = 6, most: int = 50_000, job: Any = None) -> dict[str, str]:
    """``{offset: text}`` for each printable run in the file, at most *most* of them."""
    pattern = re.compile(rb"[\x20-\x7e\t]{%d,}" % max(shortest, 1))
    found: dict[str, str] = {}
    carry = b""
    carry_at = 0
    at = 0
    skipping = False
    stream.seek(0)
    while at < size and len(found) < most:
        if job is not None:
            if job.stopped:
                break
            job.position = at
        chunk = stream.read(CHUNK)
        if not chunk:
            break
        if skipping:
            # The rest of a run already shown, cut: passed over.
            lead = _PRINTABLE.match(chunk)
            skip = lead.end() if lead else 0
            skipping = skip == len(chunk)
            at += skip
            chunk = chunk[skip:]
            if not chunk:
                continue
        data = carry + chunk
        base = carry_at if carry else at
        # A run reaching the end of the chunk may go on into the next.
        tail = re.search(rb"[\x20-\x7e\t]*\Z", data)
        cut = tail.start() if tail else len(data)
        for match in pattern.finditer(data, 0, cut):
            found[f"{base + match.start():#x}"] = match.group().decode("ascii")[:LONGEST]
            if len(found) >= most:
                break
        carry, carry_at = data[cut:], base + cut
        if len(carry) > CARRY_LIMIT:
            # A run longer than any string shown: shown now, the rest of it passed over.
            found[f"{carry_at:#x}"] = carry.decode("ascii")[:LONGEST]
            carry, skipping = b"", True
        at += len(chunk)
    if carry and len(found) < most and len(carry) >= shortest and not (job is not None and job.stopped):
        found[f"{carry_at:#x}"] = carry.decode("ascii")[:LONGEST]
    return found
