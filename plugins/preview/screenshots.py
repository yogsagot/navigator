"""The preview plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin
loaded (``scenes(tool)``): written to ``navigator_plugin_preview/docs/CODE/shots/editor-preview.svg``
and ``.ans``.  Beside the package, so never in its wheel."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any


async def _editor_preview(app: Any, tool: Any) -> Any:
    from navigator.lib.config.file_history import open_editor
    from navigator_plugin_preview import preview_view

    path = Path("notes.md")
    path.write_text(tool.NOTES_MD)
    tool.pinned(path)
    window = await open_editor(app.shell.desktop, path)
    tool._placed(app, window, 80, 18)
    window.toggle_pane(preview_view.PANE)
    await asyncio.sleep(0.05)
    await tool._until(lambda: window.pane_widget(preview_view.PANE).page is not None)
    await tool._until(lambda: window.editor._lex_stop is None and window.editor._lexed > 0)
    return window


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("editor-preview", lambda app: _editor_preview(app, tool), size=(84, 24))]
