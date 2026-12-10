"""SysVinit as root: an init script's own actions, ``update-rc.d``/``chkconfig``, the scripts' ``status``.

The root helper's copy (``navigator.lib.system.roothelper``): what Utilities > Services -- the services
plugin -- asks done as root, kept in Navigator itself so that no plugin's code ever runs as root.  Copied
from the plugin's backend, trimmed to what the helper's ``service``, ``service_states``, ``after_edit`` and
``journal_follow`` ops need; the two are kept alike by hand.
"""

from __future__ import annotations

import errno
import os
import re
import stat
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from navkit.i18n import tr

from navigator.lib.system.rootservices import common
from navigator.lib.system.rootservices.common import Unit
from navigator.lib.system.which import which as _which

#: A state no one may read without root, as the services plugin calls it.
UNKNOWN = "?"


#: Where the scripts are, the first there.
INIT_DIRS = (Path("/etc/init.d"), Path("/etc/rc.d/init.d"))


#: Where ``rc<N>.d`` are: Debian's ``/etc/rc2.d``, Red Hat's ``/etc/rc.d/rc2.d``.
RC_BASES = (Path("/etc"), Path("/etc/rc.d"))


#: The runlevels a service's start-up is told by: multi-user ones, and ``S``, boot.
RUNLEVELS = ("S", "1", "2", "3", "4", "5")


#: Never listed: not services, or what takes the system down.
HIDDEN = frozenset({
    "rc", "rcS", "rc.local", "README", "skeleton", "functions", "halt", "reboot", "single", "sendsigs",
    "killprocs", "umountfs", "umountnfs.sh", "umountroot", "killall", "netfs-shutdown",
})


#: The actions every script has.
SCRIPT_VERBS = ("start", "stop", "restart", "reload")


#: How long one script's ``status`` may take, and how many run at once.
STATUS_TIMEOUT = 3.0


PARALLEL = 8


#: Who must own a script the root helper runs.
OWNER = 0


#: A script's name: never an option, never a path.
SERVICE_NAME = re.compile(r"[A-Za-z0-9_@:+][A-Za-z0-9._@:+-]*")


#: A ``case`` that handles ``status``: ``status)``, ``status|``, ``"status")``...
_STATUS_CASE = re.compile(r"""(?m)(?:^|[\s|(])["']?status["']?\s*[|)]""")


#: How much of a script is read.
_SCRIPT_BYTES = 64 * 1024


def valid_service(name: str) -> bool:
    """Whether *name* may be an init script's: letters, digits and ``._@:+-``, not starting with a dot or a
    dash, at most 255 long."""
    return len(name) <= 255 and SERVICE_NAME.fullmatch(name) is not None


def init_dir() -> Path | None:
    """The directory the init scripts are in (:data:`INIT_DIRS`), or None."""
    return next((where for where in INIT_DIRS if where.is_dir()), None)


def _read(path: Path) -> str:
    try:
        with open(path, "rb") as handle:
            return handle.read(_SCRIPT_BYTES).decode("utf-8", "replace")
    except OSError:
        return ""


def header(script: str) -> dict[str, str]:
    """The LSB header's fields (``Short-Description``, ``Default-Start``...),
    with Red Hat's ``description`` and ``chkconfig`` where there is no LSB one."""
    fields: dict[str, str] = {}
    inside = False
    last = ""
    for line in script.splitlines():
        if line.startswith("### BEGIN INIT INFO"):
            inside = True
            continue
        if line.startswith("### END INIT INFO"):
            break
        if inside:
            match = re.match(r"^#\s*([A-Za-z-]+):\s*(.*)$", line)
            if match:
                last = match.group(1)
                fields[last] = match.group(2).strip()
            elif last and re.match(r"^#(\s{2,}|\t)", line):
                fields[last] = (fields[last] + " " + line[1:].strip()).strip()
    if not fields:
        for line in script.splitlines()[:40]:
            match = re.match(r"^#\s*(description|chkconfig):\s*(.*?)\s*\\?$", line)
            if match:
                fields.setdefault(match.group(1), match.group(2))
    return fields


def shutdown_only(fields: dict[str, str]) -> bool:
    """Whether a script's header starts it only to take the system down
    (halt, reboot): runlevels 0 and 6, or none, and stopped in 0 or 6."""
    if "Default-Start" not in fields and "Default-Stop" not in fields:
        return False
    starts = set(fields.get("Default-Start", "").split())
    stops = set(fields.get("Default-Stop", "").split())
    return starts <= {"0", "6"} and bool(stops & {"0", "6"})


def has_status(script: str) -> bool:
    """Whether the script handles a ``status`` action -- the only ones asked."""
    return _STATUS_CASE.search(script) is not None


def scripts() -> dict[str, Path]:
    """Every service's script, by name: executable files, :data:`HIDDEN` and
    the shutdown-only left out."""
    where = init_dir()
    if where is None:
        return {}
    found = {}
    try:
        entries = sorted(where.iterdir())
    except OSError as error:
        raise OSError(error.errno, error.strerror, str(where)) from error
    for path in entries:
        name = path.name
        if (name in HIDDEN or not valid_service(name) or ".dpkg-" in name or name.endswith((".rpmnew", ".rpmsave"))
                or not path.is_file() or not os.access(path, os.X_OK)):
            continue
        if shutdown_only(header(_read(path))):
            continue
        found[name] = path
    return found


def _rc_dir(level: str) -> Path | None:
    return next((base / f"rc{level}.d" for base in RC_BASES if (base / f"rc{level}.d").is_dir()), None)


def _linked_at_all(name: str) -> bool:
    for level in ("0", *RUNLEVELS, "6"):
        where = _rc_dir(level)
        if where is None:
            continue
        try:
            if any(re.fullmatch(rf"[SK]\d\d{re.escape(name)}", entry) for entry in os.listdir(where)):
                return True
        except OSError:
            continue
    return False


def state_of(path: Path) -> tuple[str, str]:
    """*path*'s ``status``: ``running``, ``fail`` (dead, a pid or lock file
    left), ``stopped``, :data:`UNKNOWN` (code 4 or refused: root may know) or
    ``unknown`` (no status action, no answer, or one LSB does not have)."""
    if not has_status(_read(path)):
        return "unknown", "no status action"
    try:
        result = common.run([str(path), "status"], timeout=STATUS_TIMEOUT)
    except OSError:
        return "unknown", "no answer"
    said = (result.stdout + result.stderr).lower()
    if result.returncode == 0:
        return "running", ""
    if result.returncode in (1, 2):
        return "fail", "pid file left" if result.returncode == 1 else "lock file left"
    if result.returncode == 3:
        return "stopped", ""
    if result.returncode == 4 or any(words in said for words in common.REFUSALS):
        return UNKNOWN, ""
    return "unknown", f"status {result.returncode}"


def states() -> dict[str, tuple[str, str]]:
    """Every listed script's state, :data:`PARALLEL` at a time -- also the root
    helper's ``service_states``, which runs these fixed ``status`` actions."""
    found = scripts()
    if not found:
        return {}
    with ThreadPoolExecutor(max_workers=PARALLEL, thread_name_prefix="nav-sysv-status") as pool:
        return dict(zip(found, pool.map(state_of, found.values())))


def enabler() -> str | None:
    """What enables a service here: ``update-rc.d``, ``chkconfig``, or None."""
    return next((tool for tool in ("update-rc.d", "chkconfig") if _which(tool)), None)


def verbs() -> tuple[str, ...]:
    """What may be done to a service here: the scripts' own actions, and enable/disable when there is a tool
    for them (:func:`enabler`)."""
    return SCRIPT_VERBS + (("enable", "disable") if enabler() else ())


def _ran(argv: list[str], name: str) -> None:
    result = common.run(argv)
    if result.returncode == 0:
        return
    if result.returncode == 4:
        # LSB's "user had insufficient privilege".
        said = (result.stderr or result.stdout or "").strip().splitlines()
        raise OSError(errno.EPERM, said[-1] if said else os.strerror(errno.EPERM), name)
    raise common.failure(result, name)


def act(unit: Unit, verb: str) -> None:
    """*verb* done to *unit*: its script for what it is doing, ``update-rc.d``
    or ``chkconfig`` for whether it starts.  Raises ``OSError`` -- ``EPERM``
    when refused."""
    name = unit.name
    script = scripts().get(name) if valid_service(name) else None
    if verb not in verbs() or script is None:
        raise OSError(errno.EINVAL, tr("Not something Navigator does to a service"), name)
    if verb in SCRIPT_VERBS:
        _ran([str(script), verb], name)
        return
    tool = enabler()
    if tool == "update-rc.d":
        if verb == "enable" and not _linked_at_all(name):
            _ran(["update-rc.d", name, "defaults"], name)
        _ran(["update-rc.d", name, verb], name)
    else:
        if verb == "enable":
            _ran(["chkconfig", "--add", name], name)
        _ran(["chkconfig", name, "on" if verb == "enable" else "off"], name)


class SysVinit:
    """What the helper does through SysVinit."""

    name = "sysvinit"
    reload_after_edit = False
    states_need_root = True

    @property
    def verbs(self) -> tuple[str, ...]:
        """The script's actions, and enable/disable only with a tool for them."""
        return verbs()

    def valid_name(self, name: str) -> bool:
        """Whether *name* may go on the manager's command line as a service's."""
        return valid_service(name)

    def installed(self, name: str) -> bool:
        """A listed script root owns and nobody else may write: the only
        kind the root helper runs."""
        script = scripts().get(name)
        if script is None:
            return False
        try:
            info = os.stat(script)
        except OSError:
            return False
        return info.st_uid == OWNER and not info.st_mode & (stat.S_IWGRP | stat.S_IWOTH)

    def act(self, unit: Unit, verb: str) -> None:
        """*verb* (one of :attr:`verbs`) done to *unit*, as root."""
        act(unit, verb)

    def after_edit(self, user: bool) -> None:
        """What makes an edited unit file count (systemd's daemon-reload); nothing for the others."""
        pass

    def states(self) -> dict[str, tuple[str, str]]:
        """Every service's ``(state, sub)``, read by the manager's own fixed status command."""
        return states()


BACKEND = SysVinit()
