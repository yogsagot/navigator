"""Mail files read into archive members: names, text, HTML, attachments, forwarded messages, and sniffing."""

from __future__ import annotations

from conftest import mbox, message

from navigator_plugin_mail import reader


def listing(archive):
    return {info.path: info for info in archive.infolist()}


def read(archive, name):
    info = listing(archive)[name]
    with archive.open(info) as stream:
        return stream.read()


def test_an_eml_holds_its_text_html_raw_message_and_attachments(tmp_path):
    made = message("Report", html="<p>Hi</p>", attachments=[("data.csv", b"a,b\n1,2\n", "text/csv"),
                                                              ("data.csv", b"other", "text/csv"),
                                                              ("", b"\x89PNG", "image/png")])
    path = tmp_path / "report.eml"
    path.write_bytes(made.as_bytes())
    archive = reader.open_mail(path)
    names = set(listing(archive))
    assert names == {"message.txt", "message.html", "message.eml", "data.csv", "data (2).csv", "attachment-3.png"}
    text = read(archive, "message.txt").decode()
    assert text.startswith("From: Ann <ann@example.org>\nTo: Bob <bob@example.org>")
    assert "Subject: Report" in text and "Plain body." in text
    assert read(archive, "message.html").strip() == b"<p>Hi</p>"
    assert read(archive, "data.csv") == b"a,b\n1,2\n" and read(archive, "data (2).csv") == b"other"
    assert read(archive, "message.eml") == made.as_bytes()
    assert listing(archive)["data.csv"].size == 8


def test_an_mbox_is_a_directory_a_message(tmp_path):
    first = message("First one", date="Tue, 01 Dec 2026 10:00:00 +0000")
    second = message("Second / with a slash", attachments=[("notes.txt", b"notes", "text/plain")],
                     date="Wed, 02 Dec 2026 11:00:00 +0000")
    third = message("Fwd: hi", forwarded=message("Inner subject"))
    path = mbox(tmp_path / "Inbox.mbox", [first, second, third])
    archive = reader.open_mail(path)
    folders = sorted(info.path for info in archive.infolist() if info.is_dir)
    assert folders[0].startswith("1 2026-12-0") and folders[0].endswith("First one")
    assert folders[1].endswith("Second _ with a slash")
    assert any(info.path.startswith(folders[1] + "/notes.txt") for info in archive.infolist())
    assert read(archive, folders[1] + "/notes.txt") == b"notes"
    forwarded = [info.path for info in archive.infolist() if info.path.startswith(folders[2] + "/")
                 and info.path.endswith(".eml") and not info.path.endswith("message.eml")]
    assert forwarded == [folders[2] + "/Inner subject.eml"]
    assert b"Subject: Inner subject" in read(archive, forwarded[0])
    assert dict(archive.details())["Files"] == "3"


def test_a_from_line_inside_a_chunk_boundary_is_found(tmp_path, monkeypatch):
    monkeypatch.setattr(reader, "CHUNK", 7)
    path = mbox(tmp_path / "small.mbox", [message("A"), message("B")])
    assert len(reader.scan_mbox(path)) == 2


def test_sniffing(tmp_path):
    assert reader.sniff(tmp_path, b"From someone Tue Dec  1\nSubject: x\n")
    assert reader.sniff(tmp_path, b"Received: from x\nFrom: a@b\nSubject: s\n\nbody")
    assert not reader.sniff(tmp_path, b"Package: foo\nVersion: 1\nArchitecture: all\n")  # a Debian control file
    assert not reader.sniff(tmp_path, b"PK\x03\x04")
    assert not reader.sniff(tmp_path, b"# notes\nFrom: me\n")
