"""``[plugin_lsp]`` in ``navigator.ini``: whether a new editor opens its text on a language server.

Navigator's ``[editor] language_servers`` until the language servers became this plugin (2026-12-11); the old key
is dropped, not carried (``navigator.settings.OBSOLETE``)."""

from __future__ import annotations

from typing import cast

from navigator.settings import SETTINGS, Section, Setting


class LspData(Section):
    """The language servers' switch for new editors. Not DN's, which knew no
    language beyond DN.HGL's colours: a departure, asked for."""

    name = "plugin_lsp"
    title = "Language server"

    #: Off by default -- it runs programs.  Editor > Options > *Language
    #: server* switches it per text.
    enabled: bool = Setting(False, doc="A new editor opens its text on the language server lsp.ini names for it")


def settings() -> LspData:
    """``SETTINGS.plugin_lsp``, once the plugin has registered its section."""
    return cast(LspData, getattr(SETTINGS, LspData.name))
