"""Two versions of one file side by side: Navigator's diff window, fed from git.

:class:`GitDiffWindow` is File > Compare files' ``DiffWindow`` with each side
read by a function rather than from a path -- ``repo.show("HEAD", path)``, the
index, the work tree -- and Ctrl+R reading both again.  The texts are aligned
by Navigator's own ``filediff.align`` on a thread.
"""

from __future__ import annotations

import asyncio
from typing import Any, Callable

from navkit.i18n import tr

from navigator.lib.file_ops import filediff
from navigator.widgets.viewer.diff_window.diff_window import DiffWindow


class GitDiffWindow(DiffWindow):
    """*left* and *right* read the two texts (blocking: run on a thread); the
    titles say what each side is."""

    def __init__(self, left_title: str = "", right_title: str = "", *, left: Callable[[], bytes] | None = None,
                 right: Callable[[], bytes] | None = None, model: Any = None, **kwargs: Any) -> None:
        super().__init__(left_title, right_title, model=model, **kwargs)
        self._read_left = left
        self._read_right = right
        self.title = tr("Diff {left} with {right}").format(left=left_title, right=right_title)

    def read(self) -> filediff.TextDiff:
        """Both sides read and aligned: blocking."""
        left = self._read_left() if self._read_left is not None else b""
        right = self._read_right() if self._read_right is not None else b""
        return filediff.align(left, right)

    async def compare_again(self) -> None:
        """Ctrl+R: both versions read again, the view kept where it was."""
        top = self.view.top
        self.view.model = await asyncio.to_thread(self.read)
        self.view.current = -1
        self.view.scroll_to(top)


async def open_diff(desktop: Any, left_title: str, right_title: str, left: Callable[[], bytes],
                    right: Callable[[], bytes]) -> GitDiffWindow:
    """A :class:`GitDiffWindow` read on a thread, then opened on *desktop* at its first difference."""
    window = GitDiffWindow(left_title, right_title, left=left, right=right)
    window.view.model = await asyncio.to_thread(window.read)
    desktop.open(window)
    window.view.go_to(0)
    return window
