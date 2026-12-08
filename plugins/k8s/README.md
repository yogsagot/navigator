# Kubernetes for Navigator

A Navigator plugin for `k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`: a cluster's namespaces, pods and containers as
directories, and a container's files through `kubectl exec`, as Navigator's Docker drive does through `docker exec`;
a link manager listing the running containers, and a remote shell in one. Its user's manual is
[navigator_plugin_k8s/docs/en/README.md](navigator_plugin_k8s/docs/en/README.md), F1's page under *Plugins* once it
is installed.

It needs `kubectl`. It is **not** part of Navigator's own packages; users install it from the plugin index:

```
nav plugin install k8s
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/k8s                      # Navigator with it loaded from here
nav plugin check plugins/k8s                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/k8s/tests  # its tests, against a stand-in kubectl
```

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: the scheme with its link manager (`manager=True`), live list (`live=`), remote shell (`shell=`, `closes=`) |
| `drive.py` | `K8sDrive(ExecDrive)`: the three levels above the containers, `argv(..., where=)` choosing the pod and container from the path, what is refused |
| `kube.py` | `kubectl` outside a container: contexts, namespaces, pods, kept a few seconds |

The tests stand in for `kubectl` with `tests/fake_kubectl.py`, which serves a temporary tree of namespaces, pods and
containers and runs `exec`'s commands (the exec drive's own `sh` scripts) inside the container's directory.
