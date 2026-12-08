"""A stand-in for hg, svn and jj: prints $FAKE_<NAME>_OUT (a file's contents) and logs its argv and cwd."""

import json
import os
import sys
from pathlib import Path

name = sys.argv[1]
sys.argv = [name, *sys.argv[2:]]
with open(os.environ["FAKE_LOG"], "a") as log:
    log.write(json.dumps({"tool": name, "args": sys.argv[1:], "cwd": os.getcwd(),
                          "hgplain": os.environ.get("HGPLAIN")}) + "\n")
source = os.environ.get(f"FAKE_{name.upper()}_OUT")
if source is None:
    sys.exit(1)
sys.stdout.buffer.write(Path(source).read_bytes())
