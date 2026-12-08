"""EXIF read and kept, the panel's columns and order, and transforming pictures."""

from __future__ import annotations

import datetime
import os
import time
from pathlib import Path

import pytest
from conftest import Image, picture

from navigator.lib.drives.listing import DirEntry
from navigator.lib.drives.location import Location

from navigator_plugin_photos import exif, panel, transform


def local(*parts) -> float:
    return time.mktime(datetime.datetime(*parts).timetuple())


def test_facts_date_camera_and_upright_size(tmp_path):
    path = picture(tmp_path / "a.jpg", taken="2026:01:02 03:04:05", camera=("Canon", "Canon EOS R6"),
                   orientation=6, size=(40, 20))
    found = exif.read(path)
    assert found.taken == local(2026, 1, 2, 3, 4, 5)
    assert found.camera == "Canon EOS R6"  # the make not said twice
    assert (found.width, found.height) == (20, 40)  # turned by its orientation
    with_offset = picture(tmp_path / "b.jpg", taken="2026:01:02 03:04:05", offset="+02:00")
    expected = datetime.datetime(2026, 1, 2, 1, 4, 5, tzinfo=datetime.timezone.utc).timestamp()
    assert exif.read(with_offset).taken == expected
    plain = picture(tmp_path / "c.png")
    assert exif.read(plain).taken is None and exif.read(plain).width == 40
    (tmp_path / "d.jpg").write_text("not a picture")
    assert exif.read(tmp_path / "d.jpg") == exif.Facts()


def test_facts_are_kept_until_the_file_changes(tmp_path, monkeypatch):
    path = picture(tmp_path / "a.jpg", taken="2026:01:02 03:04:05")
    reads = []
    real = exif.read
    monkeypatch.setattr(exif, "read", lambda p: reads.append(p) or real(p))
    exif.facts(path)
    exif.facts(path)
    assert len(reads) == 1
    picture(path, taken="2027:01:02 03:04:05")
    os.utime(path, ns=(0, time.time_ns() + 10**9))
    assert exif.facts(path).taken == local(2027, 1, 2, 3, 4, 5)
    assert len(reads) == 2


def test_columns_and_the_order(tmp_path):
    picture(tmp_path / "late.jpg", taken="2026:05:01 00:00:00", camera=("", "Pixel 9"))
    picture(tmp_path / "early.jpg", taken="2020:05:01 00:00:00")
    (tmp_path / "notes.txt").write_text("x")
    entries = [DirEntry(name, False, 1) for name in ("late.jpg", "early.jpg", "notes.txt")]
    panel.annotate(Location.of(tmp_path), entries)
    by_name = {entry.name: entry for entry in entries}
    assert panel.taken_text(by_name["late.jpg"]) == "2026-05-01 00:00"
    assert panel.camera_text(by_name["late.jpg"]) == "Pixel 9"
    assert panel.size_text(by_name["early.jpg"]) == "40×20"
    assert panel.taken_key(by_name["early.jpg"]) < panel.taken_key(by_name["late.jpg"])
    assert panel.taken_key(by_name["notes.txt"]) is None and by_name["notes.txt"].extra is None


def test_transform_upright_smaller_stripped(tmp_path):
    path = picture(tmp_path / "a.jpg", taken="2026:01:02 03:04:05", orientation=6, size=(400, 200), gps=True)
    before = path.stat()
    plan = transform.Plan(upright=True, longest=100, strip=True)
    job = transform.TransformJob()
    written = transform.run([path], plan, job)
    assert written == [path] and not job.failed
    with Image.open(path) as image:
        assert image.size == (50, 100)  # turned upright, then made smaller
        assert not image.getexif()
    assert path.stat().st_mtime_ns == before.st_mtime_ns  # times kept
    assert [p.name for p in tmp_path.iterdir()] == ["a.jpg"]  # no temporary left


def test_transform_keeps_metadata_but_resets_the_orientation(tmp_path):
    path = picture(tmp_path / "a.jpg", taken="2026:01:02 03:04:05", orientation=6, size=(40, 20))
    transform.run([path], transform.Plan(upright=True), transform.TransformJob())
    with Image.open(path) as image:
        assert image.size == (20, 40)
        exif_data = image.getexif()
        assert exif_data.get(0x0112, 1) == 1
        assert exif_data.get_ifd(0x8769).get(0x9003) == "2026:01:02 03:04:05"


def test_converting_writes_a_new_file_beside_and_a_suffix_keeps_the_original(tmp_path):
    path = picture(tmp_path / "a.jpg")
    job = transform.TransformJob()
    written = transform.run([path], transform.Plan(upright=False, format="PNG"), job)
    assert written == [tmp_path / "a.png"] and path.exists()
    written = transform.run([path], transform.Plan(upright=False, strip=True, replace=False, suffix="_web"),
                            transform.TransformJob())
    assert written == [tmp_path / "a_web.jpg"]


def test_a_refusal_writes_nothing_and_a_bad_picture_is_noted(tmp_path):
    from navigator.lib.plugins.hooks import WriteRefused

    path = picture(tmp_path / "a.jpg")
    bad = tmp_path / "b.jpg"
    bad.write_text("not a picture")
    asked = []

    def ask(paths, exists):
        asked.append((list(paths), list(exists)))
        raise WriteRefused("no")

    with pytest.raises(WriteRefused):
        transform.run([path, bad], transform.Plan(strip=True), transform.TransformJob(), ask)
    assert asked == [([path, bad], [True, True])]
    job = transform.TransformJob()
    transform.run([path, bad], transform.Plan(strip=True), job)
    assert job.written == [path] and [p.name for p, _ in job.failed] == ["b.jpg"]
