"""runit as root: ``sv`` on a definition's link, the link made or removed, ``sv status`` read.

The root helper's copy (``navigator.lib.system.roothelper``): what Utilities > Services -- the services
plugin -- asks done as root, kept in Navigator itself so that no plugin's code ever runs as root.  Copied
from the plugin's backend, trimmed to what the helper's ``service``, ``service_states``, ``after_edit`` and
``journal_follow`` ops need; the two are kept alike by hand.
"""

from __future__ import annotations

import errno
import os
import re
from pathlib import Path

from navkit.i18n import tr

from navigator.lib.system.rootservices import common
from navigator.lib.system.rootservices.common import Unit


#: Where services are defined, the first there.
DEFINITION_DIRS = (Path("/etc/sv"), Path("/etc/runit/sv"))


#: Where enabled services are linked (``runsvdir``'s), the first there, after ``$SVDIR``.
SERVICE_DIRS = (Path("/var/service"), Path("/run/runit/service"), Path("/etc/service"), Path("/service"))


#: What may be done to a service -- here and in the root helper's ``service`` op.
VERBS = ("start", "stop", "restart", "reload", "enable", "disable")


#: How long ``sv`` waits for a start or stop to show, in seconds.
WAIT = 7


#: A service's name: its directory's, never an option, never a path.
SERVICE_NAME = re.compile(r"[A-Za-z0-9_@:+][A-Za-z0-9._@:+-]*")


#: ``sv status``'s line: the state, the service as named, and the rest.
_STATUS_LINE = re.compile(r"^(run|down|finish|fail|warning):\s+([^:]+):\s*(.*)$")


def valid_service(name: str) -> bool:
    """Whether *name* may be a service's: letters, digits and ``._@:+-``, not starting with a dot or a dash,
    at most 255 long."""
    return len(name) <= 255 and SERVICE_NAME.fullmatch(name) is not None


def definitions() -> Path | None:
    """Where services are defined here, or None."""
    return next((where for where in DEFINITION_DIRS if where.is_dir()), None)


def service_dir() -> Path | None:
    """The supervised directory enabled services are linked into, or None."""
    chosen = os.environ.get("SVDIR", "")
    candidates = ((Path(chosen),) if chosen else ()) + SERVICE_DIRS
    return next((where for where in candidates if where.is_dir()), None)


def _definition(name: str) -> Path | None:
    """*name*'s definition directory: in the definitions, else a directory
    placed in the supervised directory itself."""
    defined = definitions()
    if defined is not None and (defined / name).is_dir():
        return defined / name
    supervised = service_dir()
    if supervised is not None and (supervised / name).is_dir():
        return supervised / name
    return None


def parse_status(text: str) -> tuple[dict[str, tuple[str, str]], bool]:
    """``sv status``'s lines: ``{service: (state, sub)}``, and whether any was
    refused (``supervise/`` root's).  The sub is the uptime, or what a down
    service normally is."""
    found: dict[str, tuple[str, str]] = {}
    refused = False
    for line in text.splitlines():
        match = _STATUS_LINE.match(line.strip())
        if not match:
            continue
        state, named, rest = match.groups()
        name = Path(named.strip()).name
        if state == "warning":
            if any(words in rest.lower() for words in common.REFUSALS):
                refused = True
            else:
                # No supervisor answering (``runsv`` not running yet): no state root could read either.
                found[name] = ("fail", "")
            continue
        own = rest.split(";", 1)[0]
        seconds = re.search(r"(\d+)s\b", own)
        sub = "normally up" if "normally up" in own else "normally down" if "normally down" in own else ""
        found[name] = (state, sub or (f"{seconds.group(1)}s" if seconds else ""))
    return found, refused


def enabled_names() -> list[str]:
    """The services enabled: every directory in the supervised directory, by name; none when there is no such
    directory or it cannot be read."""
    supervised = service_dir()
    if supervised is None:
        return []
    try:
        return sorted(entry.name for entry in supervised.iterdir() if valid_service(entry.name) and entry.is_dir())
    except OSError:
        return []


def states() -> dict[str, tuple[str, str]]:
    """Every enabled service's state, by ``sv status``.  Raises ``OSError``
    -- ``EPERM`` when every one was refused."""
    supervised = service_dir()
    names = enabled_names()
    if supervised is None or not names:
        return {}
    result = common.run(["sv", "status", *(str(supervised / name) for name in names)])
    found, refused = parse_status(result.stdout + result.stderr)
    if refused and not found:
        raise OSError(errno.EPERM, tr("sv: access denied"), "sv")
    return found


def act(unit: Unit, verb: str) -> None:
    """*verb* done to *unit*: ``sv`` for what it is doing, its link for
    whether it is enabled.  Raises ``OSError`` -- ``EPERM`` when refused."""
    from navkit.i18n import tr

    name = unit.name
    if verb not in VERBS or not valid_service(name):
        raise OSError(errno.EINVAL, tr("Not something Navigator does to a service"), name)
    defined, supervised = definitions(), service_dir()
    if supervised is None:
        raise OSError(errno.ENOENT, tr("runit has no service directory here"), name)
    link = supervised / name
    if verb == "enable":
        target = defined / name if defined is not None else None
        if target is None or not target.is_dir():
            raise OSError(errno.ENOENT, tr("{unit} is not defined in {path}").format(unit=name, path=defined), name)
        if not os.path.lexists(link):
            os.symlink(target, link)
        return
    if verb == "disable":
        if not os.path.lexists(link):
            return
        real = Path(os.path.realpath(link))
        if not link.is_symlink() or defined is None or not real.is_relative_to(Path(os.path.realpath(defined))):
            raise OSError(errno.EINVAL, tr("{path} is not a link Navigator removes").format(path=link), name)
        os.unlink(link)
        return
    if not os.path.lexists(link):
        raise OSError(errno.EINVAL, tr("{unit} is not enabled: enable it first").format(unit=name), name)
    result = common.run(["sv", "-w", str(WAIT), verb, str(link)])
    if result.returncode != 0:
        raise common.failure(result, name)


class Runit:
    """What the helper does through runit."""

    name = "runit"
    verbs = VERBS
    reload_after_edit = False
    states_need_root = True

    def valid_name(self, name: str) -> bool:
        """Whether *name* may go on the manager's command line as a service's."""
        return valid_service(name)

    def installed(self, name: str) -> bool:
        """A definition by that name: nothing else is linked or run."""
        return _definition(name) is not None

    def act(self, unit: Unit, verb: str) -> None:
        """*verb* (one of :attr:`verbs`) done to *unit*, as root."""
        act(unit, verb)

    def after_edit(self, user: bool) -> None:
        """What makes an edited unit file count (systemd's daemon-reload); nothing for the others."""
        pass

    def states(self) -> dict[str, tuple[str, str]]:
        """Every service's ``(state, sub)``, read by the manager's own fixed status command."""
        return states()


BACKEND = Runit()
