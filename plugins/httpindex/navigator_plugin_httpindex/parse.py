"""A web server's directory listing read into names, and the size and time
it shows for each where it shows them.

Every common index is a page of links, one an entry, with the entry's time
and size in the text after its link: Apache's ``mod_autoindex`` (a table or
``<pre>``), nginx's ``autoindex``, lighttpd's ``mod_dirlisting``, Caddy's
``browse`` and Python's ``http.server`` (names only).  So a link is kept when
it names something *in this directory* -- one path segment below the page's
own, a trailing ``/`` making it a directory -- and the text up to the next
link is read for a time and a size.  Sorting links (``?C=N;O=D``), the parent
directory, links elsewhere and the page's own furniture are passed over.
"""

from __future__ import annotations

import calendar
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

MONTHS = {name: number for number, name in enumerate(calendar.month_abbr) if name}

_DATES = (
    # 2026-12-08 10:00(:00), Apache's and Caddy's
    (re.compile(r"(\d{4})-(\d{2})-(\d{2})[ T](\d{1,2}):(\d{2})(?::(\d{2}))?"), "ymd"),
    # 08-Dec-2026 10:00, nginx's and Apache's older one
    (re.compile(r"(\d{1,2})-([A-Z][a-z]{2})-(\d{4}) (\d{1,2}):(\d{2})(?::(\d{2}))?"), "dmy"),
    # 2026-Dec-08 10:00:00, lighttpd's
    (re.compile(r"(\d{4})-([A-Z][a-z]{2})-(\d{1,2}) (\d{1,2}):(\d{2})(?::(\d{2}))?"), "ymd-name"),
)
_SIZE = re.compile(r"(?<![\w.:-])(\d+(?:\.\d+)?)\s*([KMGTP]i?B?|[KMGTP]|B|bytes)?(?![\w:-])", re.IGNORECASE)
_UNITS = {"": 1, "b": 1, "bytes": 1, "k": 1 << 10, "m": 1 << 20, "g": 1 << 30, "t": 1 << 40, "p": 1 << 50}


@dataclass(frozen=True)
class Item:
    """One entry of a listing: its name, whether it is a directory, and the
    size (bytes, -1 unknown) and time (seconds, 0 unknown) the page shows."""

    name: str
    is_dir: bool
    size: int = -1
    mtime: float = 0.0


def parse_time(text: str) -> tuple[float, int, int]:
    """The first time in *text* as UTC seconds -- a listing's times are the
    server's, whose zone it does not say -- and where it was; ``(0, -1, -1)``
    for none."""
    for pattern, order in _DATES:
        found = pattern.search(text)
        if not found:
            continue
        parts = found.groups()
        try:
            if order == "ymd":
                year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
            elif order == "dmy":
                year, month, day = int(parts[2]), MONTHS[parts[1].title()], int(parts[0])
            else:
                year, month, day = int(parts[0]), MONTHS[parts[1].title()], int(parts[2])
            moment = calendar.timegm((year, month, day, int(parts[3]), int(parts[4]), int(parts[5] or 0), 0, 0, 0))
        except (KeyError, ValueError, OverflowError):
            continue
        return float(moment), found.start(), found.end()
    return 0.0, -1, -1


def parse_size(text: str) -> int:
    """The first size in *text*: ``1234``, ``12K``, ``1.5M``, ``3 GiB``; -1 for none (``-`` is a directory's)."""
    for found in _SIZE.finditer(text):
        number, unit = found.group(1), (found.group(2) or "").lower()
        unit = unit.rstrip("b").rstrip("i") if unit not in ("b", "bytes") else unit
        if unit not in _UNITS:
            continue
        return int(float(number) * _UNITS[unit])
    return -1


class _Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        #: Each link: its href, and the text after it up to the next link
        #: (not its own text: a name of digits would be read as a size).
        self.links: list[list[str]] = []
        self.hidden = 0
        self.in_link = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in ("script", "style"):
            self.hidden += 1
        elif tag == "a":
            href = dict(attrs).get("href")
            if href is not None:
                self.links.append([href, ""])
                self.in_link = True
        elif tag in ("td", "th", "br", "tr") and self.links:
            self.links[-1][1] += " "

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style") and self.hidden:
            self.hidden -= 1
        elif tag == "a":
            self.in_link = False

    def handle_data(self, data: str) -> None:
        if self.links and not self.hidden and not self.in_link:
            self.links[-1][1] += data


def entry_name(page_url: str, href: str) -> tuple[str, bool] | None:
    """What *href* on the page at *page_url* names in that directory --
    ``(name, is_dir)`` -- or None for a link to anywhere else."""
    if not href or href.startswith(("#", "?")) or "?" in href:
        return None
    base = urlsplit(page_url)
    target = urlsplit(urljoin(page_url, href))
    if (target.scheme, target.netloc) != (base.scheme, base.netloc) or target.query:
        return None
    directory = base.path if base.path.endswith("/") else base.path + "/"
    if not target.path.startswith(directory):
        return None
    rest = target.path[len(directory):]
    is_dir = rest.endswith("/")
    rest = rest.rstrip("/")
    if not rest or "/" in rest:
        return None
    name = unquote(rest)
    if name in (".", "..") or "/" in name or "\0" in name:
        return None
    return name, is_dir


def parse_listing(page: str, page_url: str) -> list[Item]:
    """The entries of the directory listing *page*, read from *page_url*, in the page's order, each once."""
    parser = _Links()
    parser.feed(page)
    parser.close()
    items: dict[str, Item] = {}
    for href, after in parser.links:
        found = entry_name(page_url, href)
        if found is None:
            continue
        name, is_dir = found
        if name in items:
            continue
        moment, start, end = parse_time(after)
        rest = after[:start] + " " + after[end:] if start >= 0 else after
        size = -1 if is_dir else parse_size(rest)
        items[name] = Item(name, is_dir, size, moment)
    return list(items.values())
