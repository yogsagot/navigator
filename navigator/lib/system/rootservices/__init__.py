"""What the root helper does to services, as root: a closed list of managers, each with its closed list of
verbs, on a name each checks -- Navigator's own copy of the services plugin's backends' root half
(:mod:`.common`, :mod:`.systemd`, :mod:`.openrc`, :mod:`.runit`, :mod:`.sysvinit`), so that the helper never
imports a plugin's code.  The plugin asks for these through ``ELEVATION.call("service", ...)`` and the
others; their names and arguments are the helper's protocol, unchanged since Services was Navigator's own.
"""

from __future__ import annotations

from typing import Any

from navigator.lib.system.rootservices import openrc, runit, systemd, sysvinit
from navigator.lib.system.rootservices.common import Unit, stop_process

#: Every manager the helper acts through, by the name the client gives.
BACKENDS: dict[str, Any] = {backend.name: backend for backend in
                            (systemd.BACKEND, openrc.BACKEND, runit.BACKEND, sysvinit.BACKEND)}

__all__ = ["BACKENDS", "Unit", "stop_process"]
