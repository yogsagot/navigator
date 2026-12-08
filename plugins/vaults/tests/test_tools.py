"""Recognising vaults, and the tools run with the password on stdin only."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import gocryptfs_vault

from navigator_plugin_vaults import tools


def test_vaults_are_recognised(tmp_path):
    go = gocryptfs_vault(tmp_path / "go")
    assert tools.detect(go) == tools.Vault("gocryptfs", go) == tools.detect(go / "gocryptfs.conf")
    cry = tmp_path / "cry"
    cry.mkdir()
    (cry / "cryfs.config").write_text("x")
    assert tools.detect(cry).kind == "cryfs"
    volume = tmp_path / "disk.hc"
    volume.write_bytes(b"x")
    assert tools.detect(volume) == tools.Vault("veracrypt", volume)
    assert tools.detect(tmp_path) is None and tools.detect(tmp_path / "missing.txt") is None


def test_mounting_sends_the_password_on_stdin_never_in_argv(fakes, tmp_path):
    go = gocryptfs_vault(tmp_path / "go")
    point = tmp_path / "point"
    with pytest.raises(tools.WrongPassword):
        tools.mount(tools.Vault("gocryptfs", go), point, "wrong")
    tools.mount(tools.Vault("gocryptfs", go), point, "open sesame")
    assert (point / "secret.txt").read_text() == "the secret"
    assert all("open sesame" not in " ".join(call["args"]) for call in fakes())
    assert fakes()[-1]["password"] == "open sesame"
    assert oct(point.stat().st_mode & 0o777) == "0o700"


def test_cryfs_is_never_run_on_a_directory_without_its_config(fakes, tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(OSError, match="cryfs.config"):
        tools.mount(tools.Vault("cryfs", empty), tmp_path / "p", "open sesame")
    assert fakes() == []
    (empty / "cryfs.config").write_text("x")
    tools.mount(tools.Vault("cryfs", empty), tmp_path / "p", "open sesame")
    assert fakes()[-1]["frontend"] == "noninteractive"


def test_veracrypt_wrong_password(fakes, tmp_path):
    volume = tmp_path / "disk.hc"
    volume.write_bytes(b"x")
    with pytest.raises(tools.WrongPassword):
        tools.mount(tools.Vault("veracrypt", volume), tmp_path / "p", "nope")
    assert "--stdin" in fakes()[-1]["args"]
