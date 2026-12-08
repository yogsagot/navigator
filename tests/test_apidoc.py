"""The library reference (``devdocs/reference/``) is what ``tools/apidoc.py``
writes from the source, and every public name has a description (the
``developer-docs`` skill)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_reference_is_fresh_and_complete():
    result = subprocess.run([sys.executable, str(ROOT / "tools" / "apidoc.py"), "--check"],
                            capture_output=True, text=True, cwd=ROOT)
    assert result.returncode == 0, result.stderr[-4000:]
