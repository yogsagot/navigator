"""A stand-in for kubectl.  $FAKE_K8S is the cluster: NAMESPACE/POD/CONTAINER/ directories, a
container's directory being its root file system; a pod holding a file ``.pending`` is not running.
``exec`` runs the command here, with every argument that is an absolute path moved under the container's
root (the scripts get their paths as "$1"...), and in its root.  Each call is logged to $FAKE_LOG."""

import json
import os
import subprocess
import sys
from pathlib import Path

args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps(args) + "\n")
root = Path(os.environ["FAKE_K8S"])
context = "test-ctx"
namespace = None
rest = []
index = 0
while index < len(args):
    word = args[index]
    if word == "--context":
        context = args[index + 1]
        index += 2
    elif word == "-n":
        namespace = args[index + 1]
        index += 2
    elif word == "--request-timeout":
        index += 2
    else:
        rest = args[index:]
        break
if context not in ("test-ctx", "other"):
    print(f'error: context "{context}" does not exist', file=sys.stderr)
    sys.exit(1)
if rest[:2] == ["config", "current-context"]:
    print("test-ctx")
    sys.exit(0)
if rest[:2] == ["config", "get-contexts"]:
    print("test-ctx\nother")
    sys.exit(0)


def pod_json(ns_dir, pod_dir):
    containers = [{"name": c.name} for c in sorted(pod_dir.iterdir()) if c.is_dir()]
    phase = "Pending" if (pod_dir / ".pending").exists() else "Running"
    return {"metadata": {"name": pod_dir.name, "namespace": ns_dir.name, "creationTimestamp": "2026-12-01T08:00:00Z"},
            "spec": {"containers": containers}, "status": {"phase": phase, "startTime": "2026-12-01T08:00:00Z"}}


if rest[:2] == ["get", "namespaces"]:
    print(json.dumps({"items": [{"metadata": {"name": d.name}} for d in sorted(root.iterdir()) if d.is_dir()]}))
elif rest[:2] == ["get", "pods"]:
    spaces = [root / namespace] if "--all-namespaces" not in rest else [d for d in sorted(root.iterdir()) if d.is_dir()]
    items = [pod_json(ns, pod) for ns in spaces if ns.is_dir() for pod in sorted(ns.iterdir()) if pod.is_dir()]
    print(json.dumps({"items": items}))
elif rest[:1] == ["exec"]:
    words = rest[1:]
    if words[0] == "-i":
        words = words[1:]
    pod, _c, container = words[0], words[1], words[2]
    command = words[words.index("--") + 1:]
    pod_dir = root / namespace / pod
    if not pod_dir.is_dir():
        print(f'Error from server (NotFound): pods "{pod}" not found', file=sys.stderr)
        sys.exit(1)
    if (pod_dir / ".pending").exists():
        print(f"error: unable to upgrade connection: container not found (\"{container}\")", file=sys.stderr)
        sys.exit(1)
    top = pod_dir / container

    def moved(word):
        return str(top) + word if word.startswith("/") else word

    if command[:2] == ["sh", "-c"]:
        command = command[:4] + [moved(word) for word in command[4:]]
    else:
        command = [command[0]] + [moved(word) for word in command[1:]]
    done = subprocess.run(command, cwd=top, stdin=sys.stdin.buffer if "-i" in rest else subprocess.DEVNULL)
    sys.exit(done.returncode)
else:
    print("fake kubectl: unknown", rest, file=sys.stderr)
    sys.exit(2)
