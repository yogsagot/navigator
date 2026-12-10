"""OpenRC as root: ``rc-service`` and ``rc-update`` on a script in ``/etc/init.d``.

The root helper's copy (``navigator.lib.system.roothelper``): what Utilities > Services -- the services
plugin -- asks done as root, kept in Navigator itself so that no plugin's code ever runs as root.  Copied
from the plugin's backend, trimmed to what the helper's ``service``, ``service_states``, ``after_edit`` and
``journal_follow`` ops need; the two are kept alike by hand.
"""

from __future__ import annotations

import errno
import re
from pathlib import Path

from navkit.i18n import tr

from navigator.lib.system.rootservices import common
from navigator.lib.system.rootservices.common import Unit


#: Its services' scripts, and the settings each reads.
INIT_D = Path("/etc/init.d")


#: What may be done to a service -- here and in the root helper's ``service`` op.
VERBS = ("start", "stop", "restart", "reload", "enable", "disable")


#: The runlevel *enable* adds a service to.
DEFAULT_RUNLEVEL = "default"


#: A service's name: its script's file name, never an option, never a path.
SERVICE_NAME = re.compile(r"[A-Za-z0-9_@:+][A-Za-z0-9._@:+-]*")


def valid_service(name: str) -> bool:
    """Whether *name* is a service's that may go on a command line."""
    return len(name) <= 255 and SERVICE_NAME.fullmatch(name) is not None


def parse_runlevels(text: str) -> dict[str, list[str]]:
    """``rc-update show --verbose``: ``{service: [runlevel, ...]}``, empty for one in none."""
    found: dict[str, list[str]] = {}
    for line in text.splitlines():
        name, bar, levels = line.partition("|")
        name = name.strip()
        if bar and valid_service(name):
            found[name] = levels.split()
    return found


def _checked(unit: Unit, verb: str) -> None:
    if verb not in VERBS or not valid_service(unit.name):
        raise OSError(errno.EINVAL, tr("Not something Navigator does to a service"), unit.name)


def _ran(argv: list[str], name: str) -> None:
    result = common.run(argv)
    if result.returncode != 0:
        raise common.failure(result, name)


def act(unit: Unit, verb: str) -> None:
    """*verb* done to *unit*: ``rc-service`` for what it is doing,
    ``rc-update`` for how it starts.  Raises ``OSError`` -- ``EPERM`` when the
    user was refused."""
    _checked(unit, verb)
    name = unit.name
    if verb == "enable":
        _ran(["rc-update", "add", name, DEFAULT_RUNLEVEL], name)
    elif verb == "disable":
        # Read again rather than taken from the row: the root helper has only the name.
        update = common.run(["rc-update", "show", "--verbose"])
        if update.returncode != 0:
            raise common.failure(update, "rc-update")
        for level in parse_runlevels(update.stdout).get(name, []):
            _ran(["rc-update", "del", name, level], name)
    else:
        _ran(["rc-service", name, verb], name)


class OpenRC:
    """What the helper does through OpenRC."""

    name = "openrc"
    verbs = VERBS
    reload_after_edit = False
    states_need_root = False

    def valid_name(self, name: str) -> bool:
        """Whether *name* may go on the manager's command line as a service's."""
        return valid_service(name)

    def installed(self, name: str) -> bool:
        """A script in ``/etc/init.d`` by that name: nothing else is run."""
        return (INIT_D / name).is_file()

    def act(self, unit: Unit, verb: str) -> None:
        """*verb* (one of :attr:`verbs`) done to *unit*, as root."""
        act(unit, verb)

    def after_edit(self, user: bool) -> None:
        """What makes an edited unit file count (systemd's daemon-reload); nothing for the others."""
        pass


BACKEND = OpenRC()
