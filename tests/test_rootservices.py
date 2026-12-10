"""The root helper's services ops (``navigator/lib/system/rootservices/``, Navigator's own copy of the services
plugin's backends' root half): a closed list of managers, each with its closed list of verbs, on a name each
checks; runit's and SysVinit's states; systemd's daemon-reload and journal.  Were the services plugin's tests
until its backends moved out (2026-12-10).

**No command reaches the machine**: every test's ``rootservices.common.run`` is a stand-in, and one a test did
not replace fails it -- a real ``systemctl restart`` would ask the desktop for a password."""

from __future__ import annotations

import errno
import os
import subprocess
import sys
import time

import pytest

from navigator.lib.system import roothelper
from navigator.lib.system.rootservices import common, openrc, runit, sysvinit, systemd


def completed(stdout: str = "", returncode: int = 0, stderr: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.CompletedProcess([], returncode, stdout, stderr)


@pytest.fixture(autouse=True)
def nothing_real(monkeypatch):
    """Any command not stood in for fails the test before it runs."""
    def refuse(argv, timeout=common.TIMEOUT):
        raise AssertionError(f"a test ran a real command: {argv}")

    monkeypatch.setattr(common, "run", refuse)


def recording(calls: list[list[str]], answer=lambda argv: completed()):
    def run(argv, timeout=common.TIMEOUT):
        calls.append(argv)
        return answer(argv)
    return run


# -- systemd ---------------------------------------------------------------------------------------------


def test_the_service_op_runs_only_a_listed_verb_of_a_known_manager_on_a_valid_name(monkeypatch):
    calls: list[list[str]] = []
    monkeypatch.setattr(common, "run", recording(calls))
    helper = roothelper._Helper()
    assert {"service", "after_edit", "journal_follow", "journal_stop", "service_states"} <= roothelper.OPS
    assert not {"systemctl", "daemon_reload"} & roothelper.OPS
    for manager, verb, unit in (("systemd", "poweroff", "cron.service"), ("systemd", "start", "--root=/x"),
                                ("systemd", "start", "a b.service"), ("upstart", "start", "cron.service"),
                                ("openrc", "mask", "sshd")):
        with pytest.raises(OSError) as refused:
            helper.service(manager, verb, unit)
        assert refused.value.errno == errno.EINVAL
    assert calls == []
    helper.service("systemd", "restart", "cron.service")
    assert calls == [["systemctl", "--no-ask-password", "restart", "--", "cron.service"]]


def test_after_edit_reloads_systemd_and_does_nothing_for_openrc(monkeypatch):
    calls: list[list[str]] = []
    monkeypatch.setattr(common, "run", recording(calls))
    roothelper._Helper().after_edit("openrc")
    assert calls == []
    roothelper._Helper().after_edit("systemd")
    assert calls == [["systemctl", "--no-ask-password", "daemon-reload"]]


LINES = "import sys, time\nfor n in range(10000):\n    print('line', n, flush=True)\n    time.sleep(0.05)\n"


def test_a_journal_is_followed_into_the_users_file_and_stopped(tmp_path, monkeypatch):
    monkeypatch.setattr(systemd, "journal_argv", lambda name, user, lines: [sys.executable, "-c", LINES])
    helper = roothelper._Helper(trusted=frozenset({os.getuid()}))
    out = tmp_path / "journal.log"
    with pytest.raises(OSError):
        helper.journal_follow("cron.service", str(out), 10)  # never created by the helper
    out.write_bytes(b"")
    with pytest.raises(OSError):
        helper.journal_follow("-x.service", str(out), 10)
    pid = helper.journal_follow("cron.service", str(out), 10)
    process = helper.journals[pid]
    try:
        deadline = time.monotonic() + 5
        while not out.stat().st_size and time.monotonic() < deadline:
            time.sleep(0.05)
        assert out.read_text().startswith("line 0")
        helper.journal_stop(12345678)  # not one of its own: nothing
        helper.journal_stop(pid)
        assert process.poll() is not None and not helper.journals
    finally:
        helper._stop_journals()


# -- OpenRC ----------------------------------------------------------------------------------------------


def test_openrc_acts_only_on_a_script_that_is_there(tmp_path, monkeypatch):
    init_d = tmp_path / "init.d"
    init_d.mkdir()
    (init_d / "crond").write_text("#!/sbin/openrc-run\n")
    monkeypatch.setattr(openrc, "INIT_D", init_d)
    calls: list[list[str]] = []
    monkeypatch.setattr(common, "run", recording(calls))
    helper = roothelper._Helper()
    with pytest.raises(OSError) as missing:
        helper.service("openrc", "start", "nosuch")
    assert missing.value.errno == errno.EINVAL and calls == []
    helper.service("openrc", "enable", "crond")
    assert calls == [["rc-update", "add", "crond", "default"]]


# -- runit -----------------------------------------------------------------------------------------------


def test_runit_s_states_are_read_and_a_definition_is_linked(tmp_path, monkeypatch):
    defined, supervised = tmp_path / "sv", tmp_path / "service"
    for name in ("sshd", "crond", "ntpd"):
        (defined / name).mkdir(parents=True)
        (defined / name / "run").write_text("#!/bin/sh\nexec true\n")
    supervised.mkdir()
    (supervised / "sshd").symlink_to(defined / "sshd")
    (supervised / "crond").symlink_to(defined / "crond")
    monkeypatch.setattr(runit, "DEFINITION_DIRS", (defined,))
    monkeypatch.setattr(runit, "SERVICE_DIRS", (supervised,))
    monkeypatch.delenv("SVDIR", raising=False)
    status = (f"run: {supervised}/crond: (pid 12) 3600s; run: log: (pid 9) 3600s\n"
              f"down: {supervised}/sshd: 10s, normally up\n")
    calls: list[list[str]] = []
    monkeypatch.setattr(common, "run", recording(calls, lambda argv: completed(status)))
    helper = roothelper._Helper()
    assert helper.service_states("runit") == {"crond": ["run", "3600s"], "sshd": ["down", "normally up"]}
    with pytest.raises(OSError) as everyones:
        helper.service_states("systemd")
    assert everyones.value.errno == errno.EINVAL
    with pytest.raises(OSError) as missing:
        helper.service("runit", "enable", "nosuch")
    assert missing.value.errno == errno.EINVAL
    helper.service("runit", "enable", "ntpd")
    assert os.path.islink(supervised / "ntpd")


# -- SysVinit --------------------------------------------------------------------------------------------


STATUS = 'case "$1" in\n  status) exit 3 ;;\nesac\n'


def test_sysvinit_runs_only_a_script_root_owns_and_nobody_else_may_write(tmp_path, monkeypatch):
    init_d = tmp_path / "init.d"
    init_d.mkdir()
    for name, text in (("cron", "#!/bin/sh\n# Provides: cron\n" + STATUS), ("httpd", "#!/bin/sh\n" + STATUS),
                       ("halt", "#!/bin/sh\n### BEGIN INIT INFO\n# Default-Start:\n# Default-Stop: 0\n"
                                "### END INIT INFO\n" + STATUS)):
        (init_d / name).write_text(text)
        (init_d / name).chmod(0o755)
    monkeypatch.setattr(sysvinit, "INIT_DIRS", (init_d,))
    monkeypatch.setattr(sysvinit, "RC_BASES", (tmp_path,))
    calls: list[list[str]] = []
    monkeypatch.setattr(common, "run", recording(
        calls, lambda argv: completed(returncode=3 if argv[-1] == "status" else 0)))
    helper = roothelper._Helper()
    with pytest.raises(OSError) as owned:
        helper.service("sysvinit", "start", "cron")  # owned by the test's user, not root
    assert owned.value.errno == errno.EINVAL and calls == []
    monkeypatch.setattr(sysvinit, "OWNER", os.getuid())
    helper.service("sysvinit", "start", "cron")
    assert calls == [[str(init_d / "cron"), "start"]]
    (init_d / "cron").chmod(0o775)
    with pytest.raises(OSError):
        helper.service("sysvinit", "stop", "cron")
    with pytest.raises(OSError):
        helper.service("sysvinit", "start", "halt")
    assert helper.service_states("sysvinit")["httpd"] == ["stopped", ""]
