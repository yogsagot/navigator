"""A stand-in for restic: the snapshot is the directory $FAKE_TREE, the password $FAKE_PASSWORD (when set).
Records each run's arguments and whether its password came by the environment into $FAKE_LOG."""

import json
import os
import sys
from pathlib import Path

args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps({"args": args, "password": os.environ.get("RESTIC_PASSWORD")}) + "\n")
want = os.environ.get("FAKE_PASSWORD")
if want is not None and os.environ.get("RESTIC_PASSWORD") != want:
    print("Fatal: wrong password or no key found", file=sys.stderr)
    sys.exit(12)
while args and args[0] in ("--repo", "--no-lock", "--quiet"):
    args = args[2:] if args[0] == "--repo" else args[1:]
tree = Path(os.environ["FAKE_TREE"])
command, rest = args[0], args[1:]
if command == "snapshots":
    print(json.dumps([{"time": "2026-12-08T10:15:00.123456789+00:00", "id": "ab12cd34" + "0" * 56,
                       "short_id": "ab12cd34", "hostname": "box", "paths": ["/"]}]))
elif command == "ls":
    _json, snapshot, directory = rest
    where = tree / directory.lstrip("/")
    if not where.is_dir():
        print(f"Fatal: path {directory} not found in snapshot", file=sys.stderr)
        sys.exit(1)
    print(json.dumps({"struct_type": "snapshot", "id": snapshot}))
    print(json.dumps({"struct_type": "node", "name": where.name, "type": "dir", "path": directory}))
    for child in sorted(where.iterdir()):
        kind = "symlink" if child.is_symlink() else "dir" if child.is_dir() else "file"
        node = {"struct_type": "node", "name": child.name, "type": kind,
                "path": str(Path(directory) / child.name), "mode": 0o644, "size": child.lstat().st_size,
                "mtime": "2026-12-01T08:00:00+00:00"}
        if kind == "symlink":
            node["link_target"] = os.readlink(child)
        print(json.dumps(node))
elif command == "dump":
    _snapshot, path = rest
    source = tree / path.lstrip("/")
    if not source.is_file():
        print(f"Fatal: cannot dump file: path {path} not found in snapshot", file=sys.stderr)
        sys.exit(1)
    sys.stdout.buffer.write(source.read_bytes())
else:
    sys.exit(2)
