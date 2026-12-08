"""Kubernetes pods as a drive: ``k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path``.

The first three names of a path are where: the root lists the context's
namespaces, a namespace its pods, a pod its containers -- each a directory
read with ``kubectl get`` (:mod:`.kube`) and nothing to write.  Below a
container every step is a ``kubectl exec`` of Navigator's own exec drive
(:class:`navigator.lib.drives.execdrive.ExecDrive`, Docker's and Android's
too): the same short ``sh`` scripts, the same reading and writing through
pipes.  A pod that is not running is listed, and entering it says why.

The context is the site's host, kept as written (a cluster's context is
often ``arn:aws:eks:...``); an empty one is ``kubectl``'s current context.
"""

from __future__ import annotations

import errno
import os
import stat
from pathlib import PurePosixPath
from typing import IO, Any

from navkit.i18n import tr

from navigator.lib.drives.base import CHMOD, CHOWN, FREE_SPACE, RENAME, SYMLINK, WRITE, Child, DriveGone, FileStat
from navigator.lib.drives.execdrive import ExecDrive
from navigator.lib.drives.location import Location, Site
from navigator.lib.drives.sessions import Answers

from navigator_plugin_k8s import kube

DIR_MODE = stat.S_IFDIR | 0o555


def split(location: Location) -> tuple[str, str, str, PurePosixPath]:
    """``(namespace, pod, container, path in the container)``; "" for a level not reached."""
    parts = [part for part in location.path.parts if part not in ("/", ".")]
    names = (parts + ["", "", ""])[:3]
    return names[0], names[1], names[2], PurePosixPath("/", *parts[3:])


def names(location: Location) -> int:
    """How many names *location*'s path has."""
    return len([part for part in location.path.parts if part not in ("/", ".")])


def depth(location: Location) -> int:
    """0 at the root, 1 in a namespace, 2 in a pod, 3 in a container."""
    return min(names(location), 3)


class K8sDrive(ExecDrive):
    """A context's pods; inside a container, ``kubectl exec``."""

    capabilities = frozenset((WRITE, RENAME, SYMLINK, CHMOD, CHOWN, FREE_SPACE))

    def __init__(self, site: Site, *, context: str) -> None:
        super().__init__(site)
        self.context = context
        self.cluster = kube.Cluster(context)

    @property
    def name(self) -> str:
        return self.context

    # -- running inside a container -------------------------------------------------------

    def path_of(self, location: Location) -> str:
        return str(split(location)[3])

    def argv(self, words: list[str], *, stdin: bool = False, where: Any = None) -> list[str]:
        if where is None or depth(where) < 3:
            raise OSError(errno.EROFS, tr("Not inside a container: choose a namespace, a pod and a container"),
                          None if where is None else str(where))
        namespace, pod, container, _ = split(where)
        command = kube.program() or "kubectl"
        argv = [command, "--context", self.context, "-n", namespace, "exec"]
        if stdin:
            argv.append("-i")
        return [*argv, pod, "-c", container, "--", *words]

    def lost(self, text: str, status: int) -> str | None:
        lower = text.lower()
        if any(words in lower for words in kube.LOST_WORDS):
            return " ".join(text.split()) or None
        return None

    def _failure(self, text: str, status: int, where: Any) -> OSError:
        lower = text.lower()
        if any(words in lower for words in kube.GONE_WORDS):
            # The pod or container, not the cluster: that place's failure, in kubectl's words.
            return OSError(errno.ENOENT, " ".join(text.split()), None if where is None else str(where))
        return super()._failure(text, status, where)

    def missing_shell(self, text: str, status: int) -> bool:
        lower = text.lower()
        return status in (126, 127) and ("executable file not found" in lower or "no such file" in lower)

    # -- the three levels above the containers --------------------------------------------

    def _level(self, location: Location) -> list[tuple[str, FileStat]]:
        """What is in a namespace-or-higher directory, as ``(name, stat)``."""
        namespace, pod, _container, _ = split(location)
        try:
            if not namespace:
                return [(name, FileStat(DIR_MODE)) for name in self.cluster.namespaces()]
            if not pod:
                return [(each.name, FileStat(DIR_MODE if each.running else DIR_MODE & ~0o111,
                                             0, each.started, each.started))
                        for each in self.cluster.pods(namespace)]
            found = self.cluster.pod(namespace, pod)
        except OSError as error:
            text = error.strerror or str(error)
            if any(words in text.lower() for words in ("unable to connect", "connection refused", "no such host")):
                raise DriveGone(self.context, text) from error
            raise OSError(errno.EACCES if "forbidden" in text.lower() else errno.EIO, text, str(location)) from error
        if found is None:
            raise OSError(errno.ENOENT, tr("No pod {name} in {namespace}").format(name=pod, namespace=namespace),
                          str(location))
        return [(name, FileStat(DIR_MODE, 0, found.started, found.started)) for name in found.containers]

    def scan(self, location: Location, show_hidden: bool, sort: str, *, free: bool,
             **options: Any) -> tuple[list, str | None, tuple[int, str] | None]:
        if depth(location) >= 3:
            return super().scan(location, show_hidden, sort, free=free, **options)
        from navigator.lib.drives.listing import DirEntry, order_entries

        entries = [] if location.is_root else [DirEntry("..", True, 0, DIR_MODE)]
        try:
            level = self._level(location)
        except DriveGone:
            raise
        except OSError as error:
            return entries, error.strerror or str(error), None
        entries += [DirEntry(name, True, 0, st.st_mode, st.st_mtime) for name, st in level]
        order = {key: options[key] for key in ("reverse",) if key in options}
        return order_entries(entries, sort, **order), None, None

    def children(self, location: Location) -> list[Child]:
        if depth(location) >= 3:
            return super().children(location)
        return list(self._level(location))

    def _stat(self, location: Location, follow: bool) -> FileStat:
        if location.is_root:
            return FileStat(DIR_MODE)
        if names(location) <= 3:
            found = dict(self._level(location.parent)).get(location.name)
            if found is None:
                raise OSError(errno.ENOENT, os.strerror(errno.ENOENT), str(location))
            return found
        return super()._stat(location, follow)

    def free_bytes(self, location: Location) -> int | None:
        return super().free_bytes(location) if depth(location) >= 3 else None

    # -- what cannot be done above the containers, or between them -------------------------

    def _inside(self, *locations: Location) -> None:
        """``EROFS`` for anything that is not inside a container: a namespace,
        a pod or a container itself is not a file to change."""
        for location in locations:
            if names(location) <= 3:
                raise OSError(errno.EROFS, tr("Namespaces, pods and containers are not changed here"),
                              str(location))

    def _same_container(self, source: Location, dest: Location) -> None:
        if split(source)[:3] != split(dest)[:3]:
            raise OSError(errno.EXDEV, os.strerror(errno.EXDEV), str(source))

    def open_write(self, location: Location, *, append: bool = False, mode: int = 0o666) -> IO[bytes]:
        self._inside(location)
        return super().open_write(location, append=append, mode=mode)

    def mkdir(self, location: Location, mode: int = 0o777) -> None:
        self._inside(location)
        super().mkdir(location, mode)

    def rmdir(self, location: Location) -> None:
        self._inside(location)
        super().rmdir(location)

    def unlink(self, location: Location) -> None:
        self._inside(location)
        super().unlink(location)

    def rename(self, source: Location, dest: Location) -> None:
        self._inside(source, dest)
        self._same_container(source, dest)
        super().rename(source, dest)

    def replace(self, source: Location, dest: Location) -> None:
        self._inside(source, dest)
        self._same_container(source, dest)
        super().replace(source, dest)

    def symlink(self, target: str, location: Location) -> None:
        self._inside(location)
        super().symlink(target, location)

    def chmod(self, location: Location, mode: int) -> None:
        self._inside(location)
        super().chmod(location, mode)

    def chown(self, location: Location, uid: int, gid: int, *, follow: bool = True) -> None:
        self._inside(location)
        super().chown(location, uid, gid, follow=follow)

    def utime(self, location: Location, atime_ns: int, mtime_ns: int, *, follow: bool = True) -> None:
        self._inside(location)
        super().utime(location, atime_ns, mtime_ns, follow=follow)

    def writable(self, location: Location, st: Any) -> bool:
        return names(location) > 3

    def describe(self) -> list[tuple[str, str]]:
        return [("Server", self.context)]

    def close(self) -> None:
        self.cluster.forget()


def connect(site: Site, answers: Answers) -> K8sDrive:
    """*site*'s context -- ``kubectl``'s current one when it names none -- known to ``kubectl``: blocks."""
    if kube.program() is None:
        raise DriveGone(site.host or "k8s", tr("The kubectl command is not installed"))
    try:
        context = site.host or kube.current_context()
        known = kube.contexts()
    except OSError as error:
        raise DriveGone(site.host or "k8s", error.strerror or str(error)) from error
    if context not in known:
        raise DriveGone(context, tr("kubectl knows no context {name}").format(name=context))
    return K8sDrive(site, context=context)


def available() -> str | None:
    """Why pods cannot be reached here (no ``kubectl``), or None.  Every drive module answers this."""
    return kube.available()


__all__ = ["K8sDrive", "available", "connect", "depth", "names", "split"]
