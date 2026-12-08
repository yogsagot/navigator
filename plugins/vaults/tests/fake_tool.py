"""A stand-in for gocryptfs, cryfs, veracrypt and fusermount3.  "Mounting" puts $FAKE_PLAIN's files in the
mount point and marks it in $FAKE_MOUNTED; unmounting empties it.  The password is read from stdin and
checked against $FAKE_PASSWORD; each run's argv, password and environment flag are logged to $FAKE_LOG."""

import json
import os
import shutil
import sys
from pathlib import Path

name, args = sys.argv[1], sys.argv[2:]
password = None
if name != "fusermount3" and "--dismount" not in args:
    password = sys.stdin.readline().rstrip("\n")
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps({"tool": name, "args": args, "password": password,
                          "frontend": os.environ.get("CRYFS_FRONTEND")}) + "\n")
mounted = Path(os.environ["FAKE_MOUNTED"])
marks = set(mounted.read_text().split("\n")) - {""} if mounted.exists() else set()
if name == "fusermount3" or "--dismount" in args:
    point = args[-1]
    if os.environ.get("FAKE_BUSY_ONCE") and not Path(point + ".was-busy").exists():
        Path(point + ".was-busy").write_text("")
        print(f"fusermount3: failed to unmount {point}: Device or resource busy", file=sys.stderr)
        sys.exit(1)
    for child in Path(point).iterdir():
        child.unlink()
    marks.discard(point)
    mounted.write_text("\n".join(marks))
    sys.exit(0)
if password != os.environ["FAKE_PASSWORD"]:
    if name == "gocryptfs":
        print("Password incorrect.", file=sys.stderr)
        sys.exit(12)
    if name == "cryfs":
        print("Error 11: Wrong password", file=sys.stderr)
        sys.exit(11)
    print("Error: Incorrect password or not a VeraCrypt volume.", file=sys.stderr)
    sys.exit(1)
point = args[-1]
for child in Path(os.environ["FAKE_PLAIN"]).iterdir():
    shutil.copy(child, Path(point) / child.name)
marks.add(point)
mounted.write_text("\n".join(marks))
