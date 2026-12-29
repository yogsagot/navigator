"""The k8s drive against the stand-in kubectl: the three levels, files in a container, and what is refused."""

from __future__ import annotations

import errno
import sys
from pathlib import PurePosixPath

import pytest

from navigator.lib.drives.base import DriveGone
from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_k8s import drive as k8s
from navigator_plugin_k8s import live, shell_argv, shell_closes


# The fake kubectl runs the drive's commands here, and the drive speaks GNU's
# and toybox's stat -c, as inside a container; macOS's BSD stat has no -c.
needs_gnu_stat = pytest.mark.skipif(not sys.platform.startswith("linux"), reason="the fake kubectl needs GNU stat")


def at(path: str, context: str = "") -> Location:
    return Location(Site("k8s", "", context), PurePosixPath(path))


def names(drive, path: str) -> list[str]:
    entries, error, _ = drive.scan(at(path), False, "name", free=False)
    assert error is None, error
    return [entry.name for entry in entries]


def connected() -> k8s.K8sDrive:
    return k8s.connect(Site("k8s", "", ""), Answers())


def test_the_levels_namespaces_pods_containers(cluster):
    drive = connected()
    assert drive.context == "test-ctx"
    assert names(drive, "/") == ["default", "kube-system"]
    assert names(drive, "/default") == ["..", "batch-1", "web-1"]
    assert names(drive, "/default/web-1") == ["..", "app", "sidecar"]
    assert drive.is_dir(at("/default/web-1/app"))
    with pytest.raises(FileNotFoundError):
        drive.stat(at("/default/nobody"))


@needs_gnu_stat
def test_inside_a_container_files_are_read_and_written(cluster):
    root, calls = cluster
    drive = connected()
    assert names(drive, "/default/web-1/app") == ["..", "etc", "srv"]
    with drive.open_read(at("/default/web-1/app/etc/hosts")) as stream:
        assert stream.read() == b"127.0.0.1 localhost\n"
    with drive.open_write(at("/default/web-1/app/srv/new.txt")) as stream:
        stream.write(b"hello pod\n")
    assert (root / "default" / "web-1" / "app" / "srv" / "new.txt").read_bytes() == b"hello pod\n"
    assert drive.stat(at("/default/web-1/app/srv/new.txt")).st_size == 10
    drive.rename(at("/default/web-1/app/srv/new.txt"), at("/default/web-1/app/srv/renamed.txt"))
    assert (root / "default" / "web-1" / "app" / "srv" / "renamed.txt").exists()
    execs = [call for call in calls() if "exec" in call]
    assert execs and all(call[:4] == ["--context", "test-ctx", "-n", "default"] for call in execs)
    assert any(call[call.index("exec") + 1:call.index("exec") + 5] == ["web-1", "-c", "app", "--"]
               or call[call.index("exec") + 1:call.index("exec") + 6] == ["-i", "web-1", "-c", "app", "--"]
               for call in execs)


def test_nothing_above_a_container_changes_nor_moves_between_containers(cluster):
    drive = connected()
    for path in ("/default", "/default/web-1", "/default/web-1/app"):
        with pytest.raises(OSError) as refused:
            drive.mkdir(at(path + "/x") if path.count("/") < 3 else at(path))
        assert refused.value.errno == errno.EROFS
    with pytest.raises(OSError) as refused:
        drive.rename(at("/default/web-1/app/etc/hosts"), at("/default/web-1/sidecar/hosts"))
    assert refused.value.errno == errno.EXDEV


@needs_gnu_stat
def test_a_pod_not_running_or_gone_is_that_places_failure_not_the_drives(cluster):
    drive = connected()
    entries, error, _ = drive.scan(at("/default/batch-1/job"), False, "name", free=False)
    assert "container not found" in error and [entry.name for entry in entries] == [".."]
    with pytest.raises(FileNotFoundError, match="not found"):
        drive.listing(at("/default/ghost/app"))
    assert names(drive, "/default/web-1/app") == ["..", "etc", "srv"]  # the rest still reached


def test_a_cluster_that_cannot_be_reached_is_lost(cluster):
    drive = connected()
    with pytest.raises(DriveGone):
        raise drive._failure("Unable to connect to the server: dial tcp 10.0.0.1:443: i/o timeout", 1, None)


def test_an_unknown_context_and_no_kubectl(cluster, monkeypatch):
    with pytest.raises(DriveGone, match="no context"):
        k8s.connect(Site("k8s", "", "elsewhere"), Answers())
    monkeypatch.setenv("PATH", "/nonexistent")
    assert "kubectl" in k8s.available()


def test_the_shell_and_the_live_list(cluster):
    argv = shell_argv(at("/default/web-1/app/srv", "test-ctx"))
    assert argv[0].endswith("kubectl")
    assert argv[1:] [:11] == ["--context", "test-ctx", "-n", "default", "exec", "-it", "web-1", "-c", "app", "--",
                              "sh"]
    assert argv[-1] == "/srv"
    with pytest.raises(ValueError):
        shell_argv(at("/default/web-1"))
    assert shell_closes(0) and shell_closes(130) and not shell_closes(1)
    rows = live()
    assert [caption for caption, _ in rows] == ["default/web-1/app", "default/web-1/sidecar"]
    entry = rows[0][1]
    assert (entry.scheme, entry.host, entry.path) == ("k8s", "test-ctx", "/default/web-1/app")


def test_a_context_with_colons_and_slashes_survives_its_url(cluster):
    from navigator.lib.drives import location, sessions

    sessions.register_scheme("k8s", "navigator_plugin_k8s.drive", as_written=True)
    try:
        context = "arn:aws:eks:eu-west-1:1234:cluster/prod"
        place = at("/default/web-1/app/etc", context)
        assert Location.parse(str(place)) == place
    finally:
        sessions.unregister_scheme("k8s")
