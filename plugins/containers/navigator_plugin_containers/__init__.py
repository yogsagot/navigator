"""Containers and Android devices for Navigator: their files in a panel, and a shell there.

A plugin (``plugin.toml``'s entry is :class:`ContainersPlugin`) for
``docker://``, ``podman://`` and ``adb://``: a running container's files
through ``docker exec`` / ``podman exec`` (:mod:`.docker`, :mod:`.podman`),
an Android device's through ``adb shell -T`` (:mod:`.adb`) -- every step a
process, through Navigator's ``ExecDrive``.  Utilities > Link and Remote
shell list each; the link manager is Navigator's generic one, read through a
``LinkForm`` (*Container*/*User*, *Serial*), its live list what is running
or attached now.  Navigator's own drives until 2026-12-10.
"""

from __future__ import annotations

import shlex
from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The modules that speak each scheme.
DOCKER = "navigator_plugin_containers.docker"
PODMAN = "navigator_plugin_containers.podman"
ADB = "navigator_plugin_containers.adb"
#: What a shell in a container runs: the user's login shell, else ``sh``.
LOGIN = 'exec "${SHELL:-/bin/sh}" -l'
#: The statuses ``docker exec`` (and ``podman exec``) exit with when they fail
#: themselves: the daemon refused (125), nothing to run (126, 127).
EXEC_FAILED = frozenset({125, 126, 127})
#: ``adb``'s own failure, as ``ssh``'s is.
ADB_FAILED = 255


def _directory(location: Any) -> str:
    """*location*'s directory, or ``""`` for none (``.``): the container's working directory, a device's start."""
    return "" if str(location.path) in ("", ".") else str(location.path)


def engine_shell(location: Any) -> list[str]:
    """Remote shell's command for a container: ``ENGINE exec -it`` in its directory, as its user."""
    site = location.site
    words = [site.scheme, "exec", "-it"]
    if site.user:
        words += ["-u", site.user]
    directory = _directory(location)
    if directory:
        words += ["-w", directory]
    return [*words, site.host, "sh", "-c", LOGIN]


def engine_closes(code: int) -> bool:
    """Whether a container's shell window closes on exit *code*: not on the engine's own failures."""
    return code not in EXEC_FAILED


def engine_title(site: Any) -> str:
    """A container's shell window's title: ``docker exec -u www web``."""
    user = f" -u {site.user}" if site.user else ""
    return f"{site.scheme} exec{user} {site.host}"


def adb_shell(location: Any) -> list[str]:
    """Remote shell's command for a device: ``adb shell -t``, in its directory when one is given."""
    from navigator_plugin_containers.adb import command, serial_of

    serial = serial_of(location.site)
    words = [command(), *(["-s", serial] if serial else []), "shell", "-t"]
    directory = _directory(location)
    if directory:
        # One word here, which adb hands the device's shell as its line.
        words.append(f"cd {shlex.quote(directory)} 2>/dev/null; exec sh")
    return words


def adb_closes(code: int) -> bool:
    """Whether a device's shell window closes on exit *code*: not on ``adb``'s own failure."""
    return code != ADB_FAILED


def adb_title(site: Any) -> str:
    """A device's shell window's title: ``adb shell R58M...``."""
    from navigator_plugin_containers.adb import serial_of

    return f"adb shell {serial_of(site)}".rstrip()


def containers_live(engine: str):
    """The live list of *engine*'s link manager: its running containers, with their images."""
    def live() -> list[tuple[str, Any]]:
        from navigator.lib.drives.profiles import Entry

        from navigator_plugin_containers import docker

        found = docker.list_containers(engine)
        width = max((len(each.name) for each in found), default=0)
        return [(f"{each.name.ljust(width)}  {each.image}".rstrip(), Entry(each.name, engine, each.name))
                for each in found]
    return live


def devices_live() -> list[tuple[str, Any]]:
    """The live list of Android's link manager: the attached devices, each by model and serial."""
    from navigator.lib.drives.profiles import Entry

    from navigator_plugin_containers import adb

    rows = []
    for device in adb.list_devices():
        site = device.site()
        caption = f"{device.model} {device.serial}".strip()
        if device.state != "device":
            caption += f" ({device.state})"
        rows.append((caption, Entry(device.model or device.serial, "adb", site.host, "", site.port)))
    return rows


def container_form(title: str, edit_title: str):
    """How a container's link manager and connect box read: *Container* and *User*, no port."""
    from navigator.lib.drives.sessions import LinkForm

    return LinkForm(
        title=title, edit_title=edit_title, hidden=("port",),
        # Letters free in the manager: ~C~onnect has C, ~D~irectory D; in the connect box ~C~ and ~U~ are.
        labels={"host": tr("Cont~a~iner"), "user": tr("Use~r~")},
        box_labels={"host": tr("~C~ontainer"), "user": tr("~U~ser")},
        tooltips={"directory": tr("Empty: the container's working directory, or a device's /sdcard")},
        live_heading=tr("Running"), live_empty=tr("No container is running"),
        missing_host=tr("Type a container's name, or choose one below"), shell_title=engine_title)


def device_form():
    """How Android's link manager and connect box read: the device's *Serial*, a networked one's port, no user."""
    from navigator.lib.drives.sessions import LinkForm

    return LinkForm(
        title=tr("Android device (adb)"), edit_title=tr("Edit Android device link (adb)"), hidden=("user",),
        labels={"host": tr("Se~r~ial")}, box_labels={"host": tr("~S~erial")},
        tooltips={"directory": tr("Empty: the container's working directory, or a device's /sdcard")},
        live_heading=tr("Connected"), live_empty=tr("No device is attached (is USB debugging on?)"),
        missing_host=tr("Type a device's serial, or choose one below"), shell_title=adb_title)


def register_schemes(register) -> None:
    """The three schemes through *register* -- ``Host.register_scheme``, or
    ``sessions.register_scheme`` in the tests."""
    register("docker", DOCKER, sign="DOCKER", name="Docker container", hint="docker", as_written=True,
             caption=tr("~D~ocker container..."), manager=True, shell=engine_shell, closes=engine_closes,
             live=containers_live("docker"),
             form=container_form(tr("Docker container"), tr("Edit Docker container link")))
    register("podman", PODMAN, sign="PODMAN", name="Podman container", hint="podman", as_written=True,
             caption=tr("~P~odman container..."), manager=True, shell=engine_shell, closes=engine_closes,
             live=containers_live("podman"),
             form=container_form(tr("Podman container"), tr("Edit Podman container link")))
    register("adb", ADB, sign="ADB", name="Android device (adb)", hint="adb", as_written=True,
             caption=tr("~A~ndroid device (adb)..."), manager=True, shell=adb_shell, closes=adb_closes,
             live=devices_live, form=device_form())


class ContainersPlugin(Plugin):
    """What ``plugin.toml``'s entry names: Docker, Podman and Android, each with its link manager, live list
    and remote shell."""

    def register(self) -> None:
        register_schemes(self.host.register_scheme)
