"""Running a service manager's commands: the output read in English, a refusal an ``EPERM``.

The root helper's copy (``navigator.lib.system.roothelper``): what Utilities > Services -- the services
plugin -- asks done as root, kept in Navigator itself so that no plugin's code ever runs as root.  Copied
from the plugin's backend, trimmed to what the helper's ``service``, ``service_states``, ``after_edit`` and
``journal_follow`` ops need; the two are kept alike by hand.
"""

from __future__ import annotations

import errno
import os
import signal
import subprocess
from dataclasses import dataclass
from typing import Any

from navkit.i18n import tr


#: How long one command may take before it is given up on.
TIMEOUT = 30.0


#: What a manager's tools say, in English (``LANG=C``), when they refuse a
#: user: systemd's polkit, OpenRC's own checks, the kernel's.
REFUSALS = ("access denied", "interactive authentication required", "permission denied",
            "superuser access required", "must be root", "operation not permitted")


def run(argv: list[str], timeout: float = TIMEOUT) -> subprocess.CompletedProcess[str]:
    """*argv* run with its output gathered, in English so a refusal can be
    read, and given up on after *timeout* seconds.  Raises ``OSError``."""
    environment = {**os.environ, "LANG": "C", "LC_ALL": "C", "SYSTEMD_PAGER": "", "SYSTEMD_COLORS": "0",
                   "EINFO_COLOR": "NO"}
    try:
        return subprocess.run(argv, capture_output=True, text=True, errors="replace", timeout=timeout,
                              stdin=subprocess.DEVNULL, env=environment, check=False)
    except subprocess.TimeoutExpired as error:
        raise OSError(errno.ETIMEDOUT, tr("{name} did not answer in time").format(name=argv[0]), argv[0]) from error


def failure(result: subprocess.CompletedProcess[str], name: str) -> OSError:
    """The ``OSError`` a failed command is: ``EPERM`` when the user was
    refused, so it is offered *As root*; ``EIO`` with what it said otherwise."""
    said = (result.stderr or result.stdout or "").strip() or f"exit status {result.returncode}"
    code = errno.EPERM if any(words in said.lower() for words in REFUSALS) else errno.EIO
    return OSError(code, said.splitlines()[-1].strip(" *") if code == errno.EPERM else said, name)


def stop_process(process: subprocess.Popen[Any]) -> None:
    """*process* asked to end, killed if it will not, and waited for."""
    if process.poll() is None:
        try:
            process.send_signal(signal.SIGTERM)
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
        except ProcessLookupError:
            pass


@dataclass(frozen=True, slots=True)
class Unit:
    """A service as the helper is given it: its checked name, and whether it is the user's own (systemd's)."""

    name: str
    user: bool = False
    backend: str = ""
