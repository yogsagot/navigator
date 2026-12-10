"""The encryption plugin's Help picture, painted by Navigator's ``tools/screenshot.py`` with the plugin
loaded (``scenes(tool)``): the Encrypt Files box, into ``navigator_plugin_encryption/docs/CODE/shots/``.
Beside the package, so never in its wheel."""

from __future__ import annotations

from typing import Any


async def _encryption(app: Any, tool: Any) -> Any:
    from navigator_plugin_encryption import encrypt
    from navigator_plugin_encryption.encrypt_dialog import EncryptDialog

    # Both programs to be had, whatever is installed here.
    encrypt.available = lambda: encrypt.TOOLS
    return tool._dialog(app, EncryptDialog())


def scenes(tool: Any) -> list[Any]:
    """The plugin's scenes, made with *tool*'s ``Scene``."""
    return [tool.Scene("encryption", lambda app: _encryption(app, tool))]
