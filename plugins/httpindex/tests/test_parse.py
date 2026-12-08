"""Directory listings from each common server read into names, sizes and times."""

from __future__ import annotations

import calendar

from conftest import DATA

from navigator_plugin_httpindex.parse import entry_name, parse_listing, parse_size, parse_time

URL = "http://example.org/pub/"


def read(name: str):
    return {item.name: item for item in parse_listing((DATA / name).read_text(), URL)}


def utc(*parts) -> float:
    return float(calendar.timegm((*parts, 0, 0, 0)))


def test_apache_table():
    items = read("apache.html")
    assert list(items) == ["releases", "tool-1.2.3.tar.gz", "2024", "with space.txt"]
    assert items["releases"].is_dir and items["releases"].size == -1
    assert items["tool-1.2.3.tar.gz"].size == int(1.5 * 1024 * 1024)
    assert items["tool-1.2.3.tar.gz"].mtime == utc(2026, 12, 1, 14, 2, 0)
    assert items["2024"].size == 120  # a name of digits is not taken for a size
    assert items["with space.txt"].size == 12 * 1024


def test_nginx_pre():
    items = read("nginx.html")
    assert list(items) == ["releases", "tool-1.2.3.tar.gz", "with space.txt"]
    assert items["tool-1.2.3.tar.gz"].size == 1572864
    assert items["releases"].mtime == utc(2026, 11, 30, 9, 15, 0)


def test_lighttpd_table():
    items = read("lighttpd.html")
    assert list(items) == ["releases", "tool-1.2.3.tar.gz", "with space.txt"]
    assert items["with space.txt"].size == 12 * 1024
    assert items["tool-1.2.3.tar.gz"].mtime == utc(2026, 12, 1, 14, 2, 0)


def test_only_links_into_this_directory_count():
    assert entry_name(URL, "a.txt") == ("a.txt", False)
    assert entry_name(URL, "./sub/") == ("sub", True)
    assert entry_name(URL, "/pub/abs.txt") == ("abs.txt", False)
    assert entry_name(URL, "http://example.org/pub/full.txt") == ("full.txt", False)
    for elsewhere in ("../", "/", "/other/x", "sub/deeper.txt", "?C=N;O=D", "#top", "https://example.org/pub/x",
                      "http://other.org/pub/x", "mailto:a@b"):
        assert entry_name(URL, elsewhere) is None, elsewhere


def test_sizes_and_times():
    assert parse_size(" 1234 ") == 1234 and parse_size("3 GiB") == 3 << 30 and parse_size(" - ") == -1
    assert parse_time("08-Dec-2026 10:00")[0] == utc(2026, 12, 8, 10, 0, 0)
    assert parse_time("nothing")[0] == 0.0
