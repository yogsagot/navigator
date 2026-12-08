"""Owners found in each database's format, and each package's files."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path

import pytest

from navigator_plugin_packages import index


def test_dpkg_owners_through_merged_usr_and_diversions(dpkg):
    root, _db = dpkg
    database = index.system_index()
    assert isinstance(database, index.DpkgIndex)
    # coreutils listed bin/ls; the file is usr/bin/ls, reached through the bin -> usr/bin link.
    assert database.owners(root / "usr" / "bin", ["ls", "tool", "tool.real", "nothing"]) == {
        "ls": "coreutils", "tool": "wrapper", "tool.real": "tool"}
    # A directory several packages list has no one owner.
    assert database.owners(root, ["usr"]) == {}
    assert database.packages["coreutils"].version == "9.4-3" and database.packages["coreutils"].size == 7000 * 1024
    assert "gone" not in database.packages
    assert f"{root}/usr/share/doc/coreutils/copyright" in database.files("coreutils")
    assert database.files("tool") == [f"{root}/usr", f"{root}/usr/bin", f"{root}/usr/bin/tool"]  # tool:amd64.list


def test_dpkg_is_read_again_when_it_changes_and_kept_meanwhile(dpkg):
    root, db = dpkg
    database = index.system_index()
    database.fresh()
    assert database.current
    (db / "info" / "extra.list").write_text(f"/.\n{root}/usr/bin/extra\n")
    (root / "usr" / "bin" / "extra").write_text("x")
    status = db / "status"
    status.write_text(status.read_text() + "\nPackage: extra\nStatus: install ok installed\nVersion: 1\n")
    os.utime(status, (1, 1))
    assert not database.current
    assert database.owners(root / "usr" / "bin", ["extra"]) == {"extra": "extra"}


def test_pacman_files_and_desc(tmp_path, monkeypatch):
    local = tmp_path / "local"
    entry = local / "bash-5.2-1"
    entry.mkdir(parents=True)
    (entry / "desc").write_text("%NAME%\nbash\n\n%VERSION%\n5.2-1\n\n%SIZE%\n9000\n\n%INSTALLDATE%\n1700000000\n")
    (entry / "files").write_text(f"%FILES%\n{str(tmp_path).lstrip('/')}/bin/\n{str(tmp_path).lstrip('/')}/bin/bash\n")
    (tmp_path / "bin").mkdir()
    database = index.PacmanIndex(local)
    assert database.owners(tmp_path / "bin", ["bash"]) == {"bash": "bash"}
    assert database.packages["bash"].when == 1700000000.0
    assert database.files("bash") == [f"{tmp_path}/bin", f"{tmp_path}/bin/bash"]


def test_rpm_asks_a_directorys_names_at_once(tmp_path, monkeypatch):
    bin_dir = tmp_path / "fake-bin"
    bin_dir.mkdir()
    log = tmp_path / "rpm.log"
    script = bin_dir / "rpm"
    script.write_text(f"""#!{sys.executable}
import sys
open({str(log)!r}, "a").write(" ".join(sys.argv[1:]) + "\\n")
if sys.argv[1] == "-qf":
    for path in sys.argv[5:]:
        print("bash" if path.endswith("/bash") else f"file {{path}} is not owned by any package")
elif sys.argv[1] == "-ql":
    print("/usr/bin/bash")
""")
    script.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    (tmp_path / "bin").mkdir()
    database = index.RpmIndex()
    assert database.owners(tmp_path / "bin", ["bash", "mine"]) == {"bash": "bash"}
    assert database.owners(tmp_path / "bin", ["bash", "mine"]) == {"bash": "bash"}  # kept: asked once
    assert len([line for line in log.read_text().splitlines() if line.startswith("-qf")]) == 1
    assert database.files("bash") == ["/usr/bin/bash"]


@pytest.mark.skipif(not Path("/var/lib/dpkg/info").is_dir() or shutil.which("dpkg-query") is None,
                    reason="no dpkg on this system")
def test_this_systems_dpkg_owns_its_shell():
    index.forget()
    database = index.system_index()
    real = Path(os.path.realpath("/bin/sh"))
    owner = database.owners(Path("/bin"), ["sh"]).get("sh") or database.owners(real.parent, [real.name]).get(real.name)
    assert owner  # dash on Debian and Ubuntu
    index.forget()
