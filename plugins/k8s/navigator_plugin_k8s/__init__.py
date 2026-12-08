"""Kubernetes for Navigator: pods' files in a panel, and a shell in a pod.

A plugin (``plugin.toml``'s entry is :class:`K8sPlugin`) for ``k8s://``
(:mod:`.drive`): a context's namespaces, their pods and the pods'
containers as directories, and inside a container its files -- browsed,
viewed, edited, copied in and out -- through ``kubectl exec``, as Docker's
containers are through ``docker exec``.  Utilities > Link > *Kubernetes
pod...* is a link manager whose live list is the running pods' containers;
Utilities > Remote shell > *Kubernetes pod...* opens a shell in one.
Needs ``kubectl`` and a context it knows.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

#: The module that speaks ``k8s://``.
DRIVE = "navigator_plugin_k8s.drive"
#: What a shell in a container runs: in the directory asked for, bash if there is one.
SHELL_SCRIPT = 'cd "$1" 2>/dev/null; if command -v bash >/dev/null 2>&1; then exec bash -l; fi; exec sh -l'


def shell_argv(location: Any) -> list[str]:
    """Remote shell's command for *location*: ``kubectl exec -it`` into its container."""
    from navigator_plugin_k8s import kube
    from navigator_plugin_k8s.drive import depth, split

    if depth(location) < 3:
        raise ValueError(tr("Choose a container: k8s://CONTEXT/NAMESPACE/POD/CONTAINER"))
    namespace, pod, container, inside = split(location)
    words = [kube.program() or "kubectl"]
    if location.site.host:
        words += ["--context", location.site.host]
    return [*words, "-n", namespace, "exec", "-it", pod, "-c", container, "--",
            "sh", "-c", SHELL_SCRIPT, "sh", str(inside)]


def shell_closes(code: int) -> bool:
    """Whether a shell's window closes on exit *code*: not on ``kubectl``'s own failures (1), nor 126/127."""
    return code not in (1, 126, 127)


def live() -> list[tuple[str, Any]]:
    """The running pods' containers in the current context, for the link manager's live list."""
    from navigator.lib.drives.profiles import Entry

    from navigator_plugin_k8s import kube

    context = kube.current_context()
    rows = []
    for pod in kube.Cluster(context).all_pods():
        if not pod.running:
            continue
        for container in pod.containers:
            caption = f"{pod.namespace}/{pod.name}/{container}"
            rows.append((caption, Entry(f"{pod.name}/{container}", "k8s", context,
                                        path=f"/{pod.namespace}/{pod.name}/{container}")))
    return rows


class K8sPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the scheme, with its link manager, live list and shell."""

    def register(self) -> None:
        self.host.register_scheme("k8s", DRIVE, sign="K8S", name=tr("Kubernetes pod"), hint="kubectl",
                                  as_written=True, caption=tr("~K~ubernetes pod..."), manager=True,
                                  shell=shell_argv, closes=shell_closes, live=live)
