"""restic's and borg's drives against stand-ins for the tools, and against restic itself where it is installed."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import PurePosixPath

import pytest

from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers, NeedPassword

from navigator_plugin_backups import borg, restic

REPO = "sftp:ann@backup.example.org:/srv/restic"


def at(scheme: str, path: str, repository: str = REPO) -> Location:
    return Location(Site(scheme, "", repository), PurePosixPath(path))


def names(drive, location) -> list[str]:
    entries, error, _free = drive.scan(location, False, "name", free=False)
    assert error is None, error
    return [entry.name for entry in entries]


# -- restic ----------------------------------------------------------------------------------------


def test_restic_snapshots_directories_and_files(tools):
    _tree, calls = tools
    drive = restic.connect(Site("restic", "", REPO), Answers(tried_keyring=True))
    root = names(drive, at("restic", "/"))
    assert len(root) == 1 and root[0].endswith("_ab12cd34") and root[0].startswith("2026-12-0")
    snapshot = root[0]
    assert names(drive, at("restic", f"/{snapshot}")) == ["..", "etc", "home"]
    inside = names(drive, at("restic", f"/{snapshot}/home/ann"))
    assert inside == ["..", "link", "notes.txt"]  # .profile hidden, as on the disk
    entries = drive.scan(at("restic", f"/{snapshot}/home/ann"), True, "name", free=False)[0]
    link = next(entry for entry in entries if entry.name == "link")
    assert link.is_link and link.link_target == "notes.txt"
    with drive.open_read(at("restic", f"/{snapshot}/home/ann/notes.txt")) as stream:
        assert stream.read() == b"saved notes\n"
    assert drive.stat(at("restic", f"/{snapshot}/etc/hosts")).st_size == len("127.0.0.1 localhost\n")
    assert drive.is_dir(at("restic", f"/{snapshot}/home"))
    # The repository went to restic as it was written; reading took no lock.
    assert all(call["args"][:4] == ["--repo", REPO, "--no-lock", "--quiet"] for call in calls())


def test_restic_reading_a_missing_path_fails_with_its_reason(tools):
    drive = restic.connect(Site("restic", "", REPO), Answers(tried_keyring=True))
    snapshot = names(drive, at("restic", "/"))[0]
    entries, error, _free = drive.scan(at("restic", f"/{snapshot}/nowhere"), False, "name", free=False)
    assert "not found" in error
    with pytest.raises(OSError, match="not found"):
        with drive.open_read(at("restic", f"/{snapshot}/home/ann/gone.txt")) as stream:
            stream.read()


def test_restic_password_asked_and_sent_by_the_environment_only(tools, monkeypatch):
    _tree, calls = tools
    monkeypatch.setenv("FAKE_PASSWORD", "s3cret")
    site = Site("restic", "", REPO)
    with pytest.raises(NeedPassword) as asked:
        restic.connect(site, Answers(tried_keyring=True))
    assert not asked.value.wrong and asked.value.host == REPO
    with pytest.raises(NeedPassword) as asked:
        restic.connect(site, Answers(password="nope", tried_keyring=True))
    assert asked.value.wrong
    drive = restic.connect(site, Answers(password="s3cret", tried_keyring=True))
    assert names(drive, at("restic", "/"))
    assert all("s3cret" not in " ".join(call["args"]) for call in calls())
    assert calls()[-1]["password"] == "s3cret"


def test_a_password_the_environment_gives_is_left_alone(tools, monkeypatch):
    _tree, calls = tools
    monkeypatch.setenv("FAKE_PASSWORD", "from-env")
    monkeypatch.setenv("RESTIC_PASSWORD", "from-env")
    drive = restic.connect(Site("restic", "", REPO), Answers(password="typed", tried_keyring=True))
    assert names(drive, at("restic", "/"))
    assert calls()[-1]["password"] == "from-env"


def test_no_restic_installed_is_said(tools, monkeypatch):
    monkeypatch.setenv("PATH", "/nonexistent")
    assert "restic" in restic.available()
    with pytest.raises(OSError, match="not installed"):
        restic.connect(Site("restic", "", REPO), Answers(tried_keyring=True))


# -- borg ------------------------------------------------------------------------------------------


def test_borg_archives_directories_and_files(tools):
    _tree, calls = tools
    repository = "ssh://ann@backup.example.org/./borg"
    drive = borg.connect(Site("borg", "", repository), Answers(tried_keyring=True))
    assert names(drive, at("borg", "/", repository)) == ["daily"]
    assert names(drive, at("borg", "/daily", repository)) == ["..", "etc", "home"]
    entries = drive.scan(at("borg", "/daily/home/ann", repository), True, "name", free=False)[0]
    by_name = {entry.name: entry for entry in entries}
    assert set(by_name) == {"..", ".profile", "link", "notes.txt"}
    assert by_name["link"].is_link and by_name["link"].link_target == "notes.txt"
    assert by_name["notes.txt"].mode & 0o777 == os.stat(_tree / "home" / "ann" / "notes.txt").st_mode & 0o777
    with drive.open_read(at("borg", "/daily/etc/hosts", repository)) as stream:
        assert stream.read() == b"127.0.0.1 localhost\n"
    listed = [call for call in calls() if call["args"][:2] == ["list", "--json-lines"]]
    assert len(listed) == 1  # the archive read once, then kept
    assert listed[0]["args"][2] == f"{repository}::daily"


def test_borg_passphrase(tools, monkeypatch):
    monkeypatch.setenv("FAKE_PASSWORD", "phrase")
    site = Site("borg", "", "/srv/borg")
    with pytest.raises(NeedPassword):
        borg.connect(site, Answers(tried_keyring=True))
    drive = borg.connect(site, Answers(password="phrase", tried_keyring=True))
    assert names(drive, at("borg", "/", "/srv/borg")) == ["daily"]


# -- a repository's name in a URL ------------------------------------------------------------------


def test_a_repository_survives_its_url(tools):
    from navigator.lib.drives import location, sessions

    sessions.register_scheme("restic", "navigator_plugin_backups.restic", as_written=True)
    try:
        place = at("restic", "/2026-12-08_101500_ab12cd34/home")
        text = str(place)
        assert "%2F" in text and "%3A" in text and "%40" in text
        again = Location.parse(text)
        assert again.site.host == REPO and again.path == place.path
        assert "restic" in location.AS_WRITTEN
    finally:
        sessions.unregister_scheme("restic")


# -- restic itself ---------------------------------------------------------------------------------


@pytest.mark.skipif(shutil.which("restic") is None, reason="restic is not installed")
def test_real_restic_round_trip(tmp_path, monkeypatch):
    for name in ("RESTIC_PASSWORD", "RESTIC_PASSWORD_FILE", "RESTIC_PASSWORD_COMMAND"):
        monkeypatch.delenv(name, raising=False)
    repo, source = tmp_path / "repo", tmp_path / "source"
    source.mkdir()
    (source / "a.txt").write_text("alpha\n")
    env = dict(os.environ, RESTIC_PASSWORD="pw", RESTIC_CACHE_DIR=str(tmp_path / "cache"))
    subprocess.run(["restic", "init", "--repo", str(repo)], env=env, check=True, capture_output=True)
    subprocess.run(["restic", "backup", "--repo", str(repo), str(source)], env=env, check=True,
                   capture_output=True)
    monkeypatch.setenv("RESTIC_CACHE_DIR", str(tmp_path / "cache"))
    drive = restic.connect(Site("restic", "", str(repo)), Answers(password="pw", tried_keyring=True))
    snapshot = names(drive, at("restic", "/", str(repo)))[0]
    inside = at("restic", f"/{snapshot}{source}/a.txt", str(repo))
    with drive.open_read(inside) as stream:
        assert stream.read() == b"alpha\n"
