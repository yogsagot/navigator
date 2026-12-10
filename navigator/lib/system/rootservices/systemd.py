"""systemd as root: ``systemctl`` on a checked unit, ``daemon-reload``, ``journalctl --follow``.

The root helper's copy (``navigator.lib.system.roothelper``): what Utilities > Services -- the services
plugin -- asks done as root, kept in Navigator itself so that no plugin's code ever runs as root.  Copied
from the plugin's backend, trimmed to what the helper's ``service``, ``service_states``, ``after_edit`` and
``journal_follow`` ops need; the two are kept alike by hand.
"""

from __future__ import annotations

import errno
import re

from navkit.i18n import tr

from navigator.lib.system.rootservices import common
from navigator.lib.system.rootservices.common import Unit


#: What may be done to a unit -- here and in the root helper's ``service`` op.
VERBS = ("start", "stop", "restart", "reload", "enable", "disable", "mask", "unmask")


#: A unit's name as systemd allows it (``unit_name_is_valid``): letters,
#: digits and ``:-_.\@``, never starting with ``-`` so it is never an option.
UNIT_NAME = re.compile(r"[A-Za-z0-9:_.\\@][A-Za-z0-9:_.\\@-]*")


def valid_unit(name: str) -> bool:
    """Whether *name* is a unit's name that may go on a command line."""
    return len(name) <= 256 and UNIT_NAME.fullmatch(name) is not None and "." in name


def _systemctl(user: bool) -> list[str]:
    return ["systemctl", "--user"] if user else ["systemctl"]


def act(unit: Unit, verb: str) -> None:
    """``systemctl VERB UNIT`` as the user, asking no password.  Raises
    ``OSError`` -- ``EPERM`` when polkit refused it."""
    if verb not in VERBS or not valid_unit(unit.name):
        raise OSError(errno.EINVAL, tr("Not something Navigator does to a unit"), unit.name)
    result = common.run([*_systemctl(unit.user), "--no-ask-password", verb, "--", unit.name])
    if result.returncode != 0:
        raise common.failure(result, unit.name)


def daemon_reload(user: bool) -> None:
    """``systemctl daemon-reload``: the unit files read again after one was
    edited.  Raises ``OSError`` -- ``EPERM`` when polkit refused it."""
    result = common.run([*_systemctl(user), "--no-ask-password", "daemon-reload"])
    if result.returncode != 0:
        raise common.failure(result, "daemon-reload")


def journal_argv(name: str, user: bool, lines: int) -> list[str]:
    """``journalctl`` following *name*'s journal, its last *lines* first."""
    return ["journalctl", "--no-pager", "--follow", "--lines", str(max(0, int(lines))), "--output", "short-iso",
            "--user-unit" if user else "--unit", name]


class Systemd:
    """What the helper does through systemd."""

    name = "systemd"
    verbs = VERBS
    reload_after_edit = True
    states_need_root = False

    def valid_name(self, name: str) -> bool:
        """Whether *name* may go on the manager's command line as a service's."""
        return valid_unit(name)

    def installed(self, name: str) -> bool:
        """Whether *name* is a service here, beyond :meth:`valid_name`."""
        return True

    def act(self, unit: Unit, verb: str) -> None:
        """*verb* (one of :attr:`verbs`) done to *unit*, as root."""
        act(unit, verb)

    def after_edit(self, user: bool) -> None:
        """What makes an edited unit file count (systemd's daemon-reload); nothing for the others."""
        daemon_reload(user)


BACKEND = Systemd()
