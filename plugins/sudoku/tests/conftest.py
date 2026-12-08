"""The sudoku plugin's tests: run from Navigator's repository root (``pytest plugins/sudoku/tests``) or from
``plugins/sudoku``.  The rules are tested apart from the window."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_sudoku"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


