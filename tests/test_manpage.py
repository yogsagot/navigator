"""``packaging/share/man/nav.1`` is written by ``tools/manpage.py`` from nav's
argument parsers: an option added, renamed or re-described leaves it stale
until the tool is run again."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def test_the_man_page_is_current():
    done = subprocess.run([sys.executable, "tools/manpage.py", "--check"], cwd=ROOT, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr


def test_every_option_of_nav_is_in_the_man_page():
    from navigator.__main__ import argument_parser

    page = (ROOT / "packaging/share/man/nav.1").read_text()
    for action in argument_parser()._actions:
        for name in action.option_strings:
            if isinstance(action, argparse.BooleanOptionalAction):
                # The pair is written once, as --[no-]NAME.
                name = name.replace("--no-", "--").replace("--", "--[no-]", 1)
            assert name.replace("-", "\\-") in page, name


@pytest.mark.skipif(not shutil.which("groff"), reason="groff is not installed")
def test_groff_reads_the_man_page_without_a_warning():
    done = subprocess.run(["groff", "-man", "-Tutf8", "-ww", "-z", "packaging/share/man/nav.1"], cwd=ROOT,
                          capture_output=True, text=True)
    assert done.returncode == 0 and not done.stderr, done.stderr
