"""The dirsizes plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin
loaded (``scenes(tool)``): written to ``navigator_plugin_dirsizes/docs/en/shots/directory-sizes.svg``
and ``.ans``.  Beside the package, so never in its wheel."""

from __future__ import annotations

from pathlib import Path
from typing import Any


async def _directory_sizes(app: Any, tool: Any) -> Any:
    from navigator_plugin_dirsizes import dirusage
    from navigator_plugin_dirsizes.dirusage import UsageNode
    from navigator_plugin_dirsizes.usage_window import UsageWindow

    # A tree written out, not read: what a file takes on the disk is the
    # file system's, and a directory's own size too.
    def tree(name: str, entries: dict[str, Any], parent: Any = None) -> Any:
        node = UsageNode(name, is_dir=True, size=4096, usage=4096, parent=parent)
        for child_name, value in entries.items():
            if isinstance(value, dict):
                child = tree(child_name, value, node)
            else:
                child = UsageNode(child_name, size=value, usage=-(-value // 4096) * 4096, parent=node)
            node.children.append(child)
            size, usage, items = child.counted()
            node.size, node.usage, node.items = node.size + size, node.usage + usage, node.items + items
        return node

    made = tree(".", {
        "src": {"navigator": {"panel.py": 412_000, "viewer.py": 268_000, "editor.py": 301_000},
                "navkit": {"screen.py": 96_000, "widget.py": 142_000}, "app.py": 12_847},
        "docs": {"manual.pdf": 2_400_000, "screenshot.svg": 181_000},
        "tests": {"test_panel.py": 88_000, "test_viewer.py": 64_000},
        "navigator.log": 183_552, "README.md": 7_482, "LICENSE": 1_071,
    })
    dirusage.scan = lambda location, job=None, **kwargs: made
    window = app.shell.desktop.open(UsageWindow(start=Path("."), manager=app.manager))
    window.take_keyboard()
    await tool._until(lambda: window.tree is not None and not window.scanning)
    window.title = "/home/user/project"
    return tool._placed(app, window, *tool.PAGE)


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("directory-sizes", lambda app: _directory_sizes(app, tool))]
