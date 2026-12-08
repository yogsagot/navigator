"""``[plugin_binaries]`` in ``navigator.ini``: the binaries plugin's own settings."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting


class BinariesData(Section):
    """Whether F3 opens a binary's tree, and how its strings are gathered."""

    name = "plugin_binaries"
    title = "Binaries"

    f3_opens: bool = Setting(True, doc="F3 on an executable or library opens its information, not its bytes")
    min_string: int = Setting(6, doc="The shortest run of printable characters listed as a string")
    max_strings: int = Setting(50000, doc="The most strings listed; 0 lists none")


def settings() -> BinariesData:
    """The section, once the plugin registered it: ``SETTINGS.plugin_binaries``."""
    return cast(BinariesData, getattr(SETTINGS, BinariesData.name))
