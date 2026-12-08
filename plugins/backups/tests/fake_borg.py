"""A stand-in for borg 1.x: one archive, "daily", holding the directory $FAKE_TREE; passphrase $FAKE_PASSWORD."""

import json
import os
import stat
import sys
from pathlib import Path

args = sys.argv[1:]
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps({"args": args, "password": os.environ.get("BORG_PASSPHRASE")}) + "\n")
want = os.environ.get("FAKE_PASSWORD")
if want is not None and os.environ.get("BORG_PASSPHRASE") != want:
    print("passphrase supplied in BORG_PASSPHRASE, by BORG_PASSCOMMAND or via BORG_PASSPHRASE_FD is incorrect.",
          file=sys.stderr)
    sys.exit(2)
tree = Path(os.environ["FAKE_TREE"])
if args[:2] == ["list", "--json"]:
    print(json.dumps({"archives": [{"name": "daily", "time": "2026-12-08T10:15:00.000000"}]}))
elif args[:2] == ["list", "--json-lines"]:
    for path in sorted(tree.rglob("*")):
        info = path.lstat()
        kind = "l" if path.is_symlink() else "d" if path.is_dir() else "-"
        item = {"type": kind, "mode": kind + stat.filemode(info.st_mode)[1:], "path": str(path.relative_to(tree)),
                "size": info.st_size if kind == "-" else 0, "mtime": "2026-12-01T08:00:00.000000"}
        if kind == "l":
            item["source"] = os.readlink(path)
        print(json.dumps(item))
elif args[:2] == ["extract", "--stdout"]:
    source = tree / args[3]
    sys.stdout.buffer.write(source.read_bytes())
else:
    print("borg: unknown", args, file=sys.stderr)
    sys.exit(2)
