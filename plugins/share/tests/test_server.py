"""The share's server over real HTTP: only the token's paths, only what was chosen, and uploads as asked."""

from __future__ import annotations

import io
import os
import zipfile
from pathlib import Path

import pytest
from conftest import fetch

from navigator_plugin_share import qr, server


@pytest.fixture
def files(tmp_path):
    here = tmp_path / "here"
    (here / "album").mkdir(parents=True)
    (here / "photo.jpg").write_bytes(b"jpeg bytes")
    (here / "album" / "a.txt").write_text("a")
    (tmp_path / "secret.txt").write_text("not shared")
    os.symlink(tmp_path / "secret.txt", here / "album" / "escape.txt")
    return here


def started(spec):
    share = server.Share(spec, host="127.0.0.1")
    return share, share.url


def test_only_the_token_and_only_what_was_chosen(files):
    share, url = started(server.ShareSpec([files / "photo.jpg", files / "album"]))
    try:
        status, page = fetch(url)
        assert status == 200 and b"photo.jpg" in page and b"album/ (zip)" in page and b"Send files" not in page
        base = url.rsplit("/", 2)[0]
        assert fetch(base + "/")[0] == 404 and fetch(base + "/wrong-token/")[0] == 404
        assert fetch(url + "f/0/photo.jpg") == (200, b"jpeg bytes")
        assert fetch(url + "f/7/x")[0] == 404 and fetch(url + "../secret.txt")[0] == 404
        status, body = fetch(url + "f/1/album.zip")
        assert status == 200 and zipfile.ZipFile(io.BytesIO(body)).namelist() == ["album/a.txt"]  # no escaping link
        status, body = fetch(url + "all.zip")
        assert sorted(zipfile.ZipFile(io.BytesIO(body)).namelist()) == ["album/a.txt", "photo.jpg"]
        assert fetch(url + "upload/x.txt", data=b"x", method="PUT")[0] == 404  # uploads off
        assert share.spec.counters.downloads == 3
    finally:
        share.stop()
    with pytest.raises(OSError):
        fetch(url)


def test_uploads_asked_numbered_capped_and_refused(files, tmp_path):
    inbox = tmp_path / "inbox"
    inbox.mkdir()
    (inbox / "note.txt").write_text("old")
    asked, told = [], []

    def ask(target):
        asked.append(target.name)
        return "no thanks" if target.name.startswith("blocked") else ""

    spec = server.ShareSpec([files / "photo.jpg"], inbox, max_upload=10, ask=ask, told=told.append)
    share, url = started(spec)
    try:
        assert b"Send files" in fetch(url)[1]
        assert fetch(url + "upload/note.txt", data=b"new", method="PUT")[0] == 201
        assert (inbox / "note (2).txt").read_text() == "new" and (inbox / "note.txt").read_text() == "old"
        assert fetch(url + "upload/..%2F..%2Fevil.txt", data=b"x", method="PUT")[0] == 201
        assert (inbox / "evil.txt").exists() and not (tmp_path / "evil.txt").exists()  # the base name only
        assert fetch(url + "upload/big.bin", data=b"x" * 11, method="PUT")[0] == 413
        assert fetch(url + "upload/blocked.txt", data=b"x", method="PUT")[0] == 403
        assert not (inbox / "blocked.txt").exists()
        assert [p.name for p in told] == ["note (2).txt", "evil.txt"]
        assert not [p for p in inbox.iterdir() if p.name.startswith(".part")]
    finally:
        share.stop()


def test_the_qr_code_rows():
    pytest.importorskip("segno")
    lines = qr.rows("http://192.168.1.20:40000/abcdefghijklmnopqrstuv/")
    assert lines and len({len(line) for line in lines}) == 1
    assert set("".join(lines)) <= {"█", "▀", "▄", " "}
    assert lines[0] == "█" * len(lines[0])  # the quiet zone: light all round
