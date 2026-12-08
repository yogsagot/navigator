"""What is asked of ``kubectl`` outside a container: the contexts, the
namespaces, the pods and their containers.  Every call blocks (a thread's
work) and fails as ``OSError`` with ``kubectl``'s own words."""

from __future__ import annotations

import json
import shutil
import subprocess
import threading
import time
from dataclasses import dataclass, field
from typing import Any

from navkit.i18n import tr

#: How long a listing of namespaces or pods is believed: entering a pod
#: takes three steps, and each would otherwise ask the server again.
TTL = 5.0
#: How long ``kubectl`` may take to answer a question.
TIMEOUT = 30

#: ``kubectl``'s words for a cluster that cannot be reached: the connection is
#: lost.  A pod or a container that is not there (any more) is only that
#: place's failure -- one drive serves every pod of the context.
LOST_WORDS = ("unable to connect to the server", "connection refused", "no such host", "i/o timeout",
              "tls handshake timeout")
#: ``kubectl``'s words for a pod or container that is not there, or not running.
GONE_WORDS = ("error from server (notfound)", "container not found", "unable to upgrade connection",
              "pod does not exist", "is not running", "cannot exec into a container in a completed pod")


def program() -> str | None:
    return shutil.which("kubectl")


def available() -> str | None:
    """Why pods cannot be reached here, or None."""
    return None if program() else tr("Kubernetes pods need the kubectl command")


def run(arguments: list[str], *, timeout: float = TIMEOUT) -> bytes:
    """``kubectl ARGUMENTS``' output; ``OSError`` with its words when it fails."""
    command = program()
    if command is None:
        raise OSError(tr("The kubectl command is not installed"))
    try:
        done = subprocess.run([command, *arguments], capture_output=True, stdin=subprocess.DEVNULL,
                              timeout=timeout)
    except subprocess.TimeoutExpired as error:
        raise OSError(tr("kubectl did not answer")) from error
    if done.returncode != 0:
        text = " ".join(done.stderr.decode("utf-8", "replace").split())
        raise OSError(text or tr("kubectl failed ({status})").format(status=done.returncode))
    return done.stdout


def current_context() -> str:
    return run(["config", "current-context"]).decode("utf-8", "replace").strip()


def contexts() -> list[str]:
    return [line.strip() for line in run(["config", "get-contexts", "-o", "name"]).decode().splitlines()
            if line.strip()]


@dataclass(frozen=True)
class Pod:
    """A pod: its namespace and name, its phase, its containers, when it started."""

    namespace: str
    name: str
    phase: str = ""
    containers: tuple[str, ...] = ()
    started: float = 0.0

    @property
    def running(self) -> bool:
        return self.phase == "Running"


def _started(text: str) -> float:
    import datetime

    try:
        return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()
    except (ValueError, AttributeError):
        return 0.0


def parse_pods(data: bytes) -> list[Pod]:
    """``kubectl get pods -o json`` read into pods."""
    found = []
    for item in json.loads(data or b"{}").get("items", ()):
        meta, spec, status = item.get("metadata", {}), item.get("spec", {}), item.get("status", {})
        names = tuple(each.get("name", "") for each in spec.get("containers", ()) if each.get("name"))
        found.append(Pod(meta.get("namespace", ""), meta.get("name", ""), status.get("phase", ""), names,
                         _started(status.get("startTime") or meta.get("creationTimestamp", ""))))
    return found


class Cluster:
    """One context's namespaces and pods, asked for and kept :data:`TTL` seconds."""

    def __init__(self, context: str) -> None:
        self.context = context
        self._lock = threading.Lock()
        self._kept: dict[Any, tuple[float, Any]] = {}

    def _cached(self, key: Any, make: Any) -> Any:
        with self._lock:
            found = self._kept.get(key)
        if found is not None and time.monotonic() - found[0] < TTL:
            return found[1]
        value = make()
        with self._lock:
            self._kept[key] = (time.monotonic(), value)
        return value

    def base(self) -> list[str]:
        return ["--context", self.context, "--request-timeout", f"{TIMEOUT}s"]

    def namespaces(self) -> list[str]:
        def make() -> list[str]:
            data = json.loads(run([*self.base(), "get", "namespaces", "-o", "json"]) or b"{}")
            return sorted(item.get("metadata", {}).get("name", "") for item in data.get("items", ()))
        return self._cached("namespaces", make)

    def pods(self, namespace: str) -> list[Pod]:
        return self._cached(("pods", namespace),
                            lambda: parse_pods(run([*self.base(), "-n", namespace, "get", "pods", "-o", "json"])))

    def pod(self, namespace: str, name: str) -> Pod | None:
        return next((pod for pod in self.pods(namespace) if pod.name == name), None)

    def all_pods(self) -> list[Pod]:
        return parse_pods(run([*self.base(), "get", "pods", "--all-namespaces", "-o", "json"]))

    def forget(self) -> None:
        with self._lock:
            self._kept.clear()
