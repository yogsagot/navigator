"""Writing a plugin for a test: a package with a ``plugin.toml`` in a
``plugins/`` directory, from a module's source written the short way --
``register(host)``, ``start(app)`` and ``stop(app)`` as plain functions,
which a :class:`navigator.plugin.Plugin` appended to the module calls.

The tests of the hooks and registries are about what a plugin does, not how
it is spelt; ``tests/test_plugin_loader.py`` and the example plugin show the
class as an author writes it."""

from __future__ import annotations

import textwrap
from pathlib import Path

#: Appended to the source: the class the manifest's ``entry`` names.
SHIM = '''

# -- added by tests/plugin_kit.py: the class the loader makes -----------------------------
import asyncio as _plugin_kit_asyncio
from navigator.plugin import Plugin as _PluginKitBase


async def _plugin_kit_call(function, app):
    if function is not None:
        result = function(app)
        if _plugin_kit_asyncio.iscoroutine(result):
            await result


class Entry(_PluginKitBase):
    def register(self):
        function = globals().get("register")
        if function is not None:
            function(self.host)

    async def start(self, app):
        await _plugin_kit_call(globals().get("start"), app)

    async def stop(self, app):
        await _plugin_kit_call(globals().get("stop"), app)
'''


def manifest(name: str, *, entry: str = "", api: int = 1, navigator: str = "", version: str = "1.0") -> str:
    lines = [f'id = "{name}"', f'name = "{name}"', f'version = "{version}"', f"api = {api}",
             f'entry = "{entry or name + ":Entry"}"']
    if navigator:
        lines.append(f'navigator = "{navigator}"')
    return "\n".join(lines) + "\n"


def write_plugin(folder: Path, name: str, source: str = "", **manifest_fields: object) -> Path:
    """``folder/name/`` with ``__init__.py`` (*source*, dedented, and the
    shim) and its ``plugin.toml``; the package's directory."""
    package = folder / name
    package.mkdir(parents=True, exist_ok=True)
    (package / "__init__.py").write_text(textwrap.dedent(source) + SHIM, encoding="utf-8")
    (package / "plugin.toml").write_text(manifest(name, **manifest_fields), encoding="utf-8")  # type: ignore[arg-type]
    return package
