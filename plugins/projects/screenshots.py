"""The projects plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin loaded
(``scenes(tool)``): a project with two files open, on the scenes' scratch directory.  Beside the package, so never
in its wheel."""

from __future__ import annotations

from pathlib import Path
from typing import Any


async def _project(app: Any, tool: Any) -> Any:
    from navigator_plugin_projects.projects import open_project

    window = await open_project(app.shell.desktop, Path(".").absolute())
    # The scratch directory's name is random: the picture calls it ``project``.
    window.project_name = lambda: "project"  # type: ignore[method-assign]
    window.tree.root.name = "project"
    tool._placed(app, window, 80, 20)
    window.tree_width = 22
    for name in ("LICENSE", "src/app.py"):
        await window.open_file(Path(name).absolute())
    src = next(node for node in window.tree.root.children() if node.name == "src")
    window.tree.expand(src)
    await tool._until(lambda: src.loaded)
    window.tree.select(next(node for node in src.children() if node.name == "app.py"))
    window.editor.focus()
    await tool.asyncio.sleep(0.05)
    await tool._until(lambda: window.editor._lex_stop is None and window.editor._lexed > 0)
    return window


def scenes(tool: Any) -> list[Any]:
    """The plugin's scene, made with *tool*'s ``Scene``."""
    return [tool.Scene("project", lambda app: _project(app, tool), size=(84, 24))]
