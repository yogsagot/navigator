"""The drive against a real server: listing, facts, reading in ranges and whole, passwords."""

from __future__ import annotations

from pathlib import PurePosixPath

import pytest
from conftest import Handler

from navigator.lib.drives.base import DriveGone
from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers, NeedPassword

from navigator_plugin_httpindex import drive as http


def site(port: int, user: str = "") -> Site:
    return Site("http", user, "127.0.0.1", port)


def at(port: int, path: str, user: str = "") -> Location:
    return Location(site(port, user), PurePosixPath(path))


def test_a_listing_as_a_panel_reads_it(served):
    _root, port = served
    drive = http.connect(site(port), Answers(start="/pub"))
    entries, error, free = drive.scan(at(port, "/pub"), False, "name", free=False)
    assert error is None and free is None
    names = [entry.name for entry in entries]
    assert names[0] == ".." and "releases" in names and "readme.txt" in names and "with space.txt" in names
    assert ".hidden" not in names
    shown = drive.scan(at(port, "/pub"), True, "name", free=False)[0]
    assert ".hidden" in [entry.name for entry in shown]
    assert next(entry for entry in entries if entry.name == "releases").is_dir
    root = drive.scan(at(port, "/"), False, "name", free=False)[0]
    assert [entry.name for entry in root] == ["pub"]  # no ".." at the root


def test_stat_asks_the_server_for_the_exact_facts(served):
    root, port = served
    drive = http.connect(site(port), Answers())
    facts = drive.stat(at(port, "/pub/data.bin"))
    assert facts.st_size == (root / "pub" / "data.bin").stat().st_size and facts.st_mtime > 0
    assert drive.is_dir(at(port, "/pub/releases"))
    with pytest.raises(FileNotFoundError):
        drive.stat(at(port, "/pub/missing.txt"))


def test_reading_whole_and_in_ranges(served):
    root, port = served
    drive = http.connect(site(port), Answers())
    with drive.open_read(at(port, "/pub/with space.txt")) as stream:
        assert stream.read() == b"spaced\n"
    reader = drive.open_random(at(port, "/pub/data.bin"))
    assert reader is not None
    whole = (root / "pub" / "data.bin").read_bytes()
    assert reader.read_at(300, 50) == whole[300:350]
    assert reader.read_at(len(whole) + 10, 5) == b""
    assert any("bytes=300-349" in line for line in Handler.seen)


def test_without_ranges_the_viewer_fetches_the_file_whole(served):
    _root, port = served
    Handler.ranges = False
    drive = http.connect(site(port), Answers())
    assert drive.open_random(at(port, "/pub/data.bin")) is None


def test_a_password_is_asked_for_and_sent_only_as_basic_auth(served):
    _root, port = served
    Handler.login = ("ann", "secret")
    with pytest.raises(PermissionError, match="asks for a login"):
        http.connect(site(port), Answers())
    with pytest.raises(NeedPassword) as asked:
        http.connect(site(port, "ann"), Answers(tried_keyring=True))
    assert not asked.value.wrong
    with pytest.raises(NeedPassword) as asked:
        http.connect(site(port, "ann"), Answers(password="wrong", tried_keyring=True))
    assert asked.value.wrong
    drive = http.connect(site(port, "ann"), Answers(password="secret", tried_keyring=True))
    assert "readme.txt" in drive.listing(at(port, "/pub", "ann"))


def test_writing_is_refused(served):
    _root, port = served
    drive = http.connect(site(port), Answers())
    assert not drive.capabilities
    with pytest.raises(OSError):
        drive.open_write(at(port, "/pub/new.txt"))


def test_a_server_that_is_not_there_is_drive_gone(served):
    _root, port = served
    drive = http.HttpIndexDrive(site(1))  # nothing listens on port 1
    with pytest.raises(DriveGone):
        drive.listing(at(1, "/"))
