"""The cron plugin's tests: run from Navigator's repository root (``pytest plugins/cron/tests``) or from
``plugins/cron``.  ``crontab`` and ``systemctl`` are stood in for by scripts on ``PATH``; the system's
crontabs are files under ``tmp_path``."""

from __future__ import annotations

import datetime
import os
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_cron"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout

TIMERS = """[{"next": 1893456000000000, "left": 100, "last": 1893369600000000, "passed": 1,
  "unit": "backup.timer", "activates": "backup.service"}]"""


@pytest.fixture
def tools(tmp_path, monkeypatch):
    """Fake ``crontab`` (its table in a file) and ``systemctl`` (one timer), and an ``/etc`` of crontabs."""
    from navigator_plugin_cron import sources

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    table = tmp_path / "user-crontab"
    table.write_text("MAILTO=me\n# backups\n*/15 * * * * echo quarter hour\n@reboot /usr/bin/startup --now\n")
    (bin_dir / "crontab").write_text(f"""#!{sys.executable}
import sys, shutil
table = {str(table)!r}
args = sys.argv[1:]
if args == ["-l"]:
    sys.stdout.write(open(table).read())
elif len(args) == 1:
    text = open(args[0]).read()
    for line in text.splitlines():
        if line.strip() and not line.startswith("#") and "=" not in line.split()[0] and len(line.split()) < 6 \\
                and not line.startswith("@"):
            sys.stderr.write('"' + args[0] + '":1: bad minute\\nerrors in crontab file, can\\'t install.\\n')
            sys.exit(1)
    shutil.copy(args[0], table)
""")
    (bin_dir / "systemctl").write_text(f"""#!{sys.executable}
import sys
if "list-timers" in sys.argv:
    print({TIMERS!r} if "--user" not in sys.argv else "[]")
""")
    for name in ("crontab", "systemctl"):
        (bin_dir / name).chmod(0o755)
    etc = tmp_path / "etc"
    (etc / "cron.d").mkdir(parents=True)
    (etc / "crontab").write_text("SHELL=/bin/sh\n17 * * * * root cd / && run-parts --report /etc/cron.hourly\n")
    (etc / "cron.d" / "certbot").write_text("0 */12 * * * root certbot -q renew\n")
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setattr(sources, "ETC", etc)
    # A fixed time, so the order is too: at 10:05 the user's */15 (10:15) comes before /etc/crontab's 17 (10:17)
    # and certbot's 0 */12 (12:00).  At a quarter past the hour it would not.
    monkeypatch.setattr(sources, "clock", lambda: datetime.datetime(2026, 1, 1, 10, 5))
    return table, etc
