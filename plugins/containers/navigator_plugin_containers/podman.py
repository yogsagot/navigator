"""A running Podman container as a drive: ``podman://[user@]container/path``.

:mod:`navigator_plugin_containers.docker` with ``podman`` spoken through: the two
command lines take the same words.  A module of its own because
:func:`available` is asked per scheme's module (``sessions.available``).
"""

from __future__ import annotations

from navigator_plugin_containers import docker
from navigator.lib.drives.location import Site
from navigator.lib.drives.sessions import Answers

ENGINE = "podman"


def program() -> str | None:
    """Where the ``podman`` command is, or None."""
    return docker.program(ENGINE)


def available() -> str | None:
    """Why Podman containers cannot be reached here -- no ``podman`` command -- or None
    (``sessions.available``)."""
    if program() is None:
        return "Podman needs the podman command"
    return None


def connect(site: Site, answers: Answers) -> docker.DockerDrive:
    """*site*'s container on Podman, through :func:`navigator_plugin_containers.docker.connect_engine`: blocks."""
    return docker.connect_engine(ENGINE, site, answers)


def list_containers() -> list[docker.Container]:
    """The running Podman containers, as ``podman ps`` lists them (on a thread); raises ``OSError`` when
    it cannot say."""
    return docker.list_containers(ENGINE)


__all__ = ["ENGINE", "available", "connect", "list_containers", "program"]
