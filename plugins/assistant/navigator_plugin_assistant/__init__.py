"""Assistant for Navigator: Claude explains files, writes shell commands and
commit messages -- only when asked, and saying first what it sends.

A plugin (``plugin.toml``'s entry is :class:`AssistantPlugin`), through the
``anthropic`` package (:mod:`.client`, the only module that speaks to it):

* *Explain this file* and *Summarise this file* (Utilities > Assistant, a
  file's right-click menu): the answer opened in the viewer, as Markdown;
* *Command from description*: a command for what you describe, put on the
  command line for you to read and run -- never run by the plugin;
* *Suggest message* in the git plugin's Commit window, when that plugin is
  there (``navigator_plugin_git.api``): the staged changes described.

Nothing is sent at start, on reading a directory or on viewing a file: only
those commands send, each what it says (:mod:`.actions`).  The key comes from
the keyring, ``ANTHROPIC_API_KEY`` or the settings (:mod:`.keys`), else the
SDK's own login.  Options > Settings > Assistant chooses the model (Claude
Opus 5.5 at first) and its effort.
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_assistant import actions, client
from navigator_plugin_assistant.commands import CommandFromDescription, ExplainFile, SummariseFile
from navigator_plugin_assistant.settings import AssistantData

#: The plugin while it runs: its cache directory is where answers are written.
PLUGIN: Any = None


def refusal(app: Any, command: Any) -> str:
    """Why the commands are greyed: no SDK, or (for a file's) no file under the cursor."""
    missing = client.available()
    if missing:
        return missing
    if isinstance(command, (ExplainFile, SummariseFile)):
        location, _entry = actions._selected_file(app)
        if location is None:
            return tr("No file is under the cursor")
    return ""


def enables(app: Any, command: Any) -> bool:
    return not refusal(app, command)


async def explain(app: Any, command: Any) -> None:
    await actions.explain_file(app, summarise=False)


async def summarise(app: Any, command: Any) -> None:
    await actions.explain_file(app, summarise=True)


async def describe_command(app: Any, command: Any) -> None:
    await actions.command_from_description(app)


def add_to_panel_menu(panel: Any, menu: Any) -> None:
    """A file's right-click menu: *Explain* and *Summarise*."""
    entry = panel.selected
    if entry is None or entry.is_dir or entry.name == "..":
        return
    menu.add_line()
    menu.add_item(tr("Assistant: explain"), ExplainFile())
    menu.add_item(tr("Assistant: summari~z~e"), SummariseFile())


class AssistantPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (AssistantData,)

    def register(self) -> None:
        global PLUGIN
        from navigator_plugin_assistant.settings_page import AssistantSettingsPage

        PLUGIN = self
        host = self.host
        for command, handler in ((ExplainFile, explain), (SummariseFile, summarise),
                                 (CommandFromDescription, describe_command)):
            host.register_command(command, handler, enables=enables, refusal=refusal)
        host.register_settings_page("settings", AssistantSettingsPage, AssistantData.name)
        host.on_close(_forget)

    async def start(self, app: Any) -> None:
        from navigator.widgets.manager.panel import Panel

        host = self.host
        menu = host.add_menu_submenu(app.shell.menu.utilities, tr("Assistant"))
        host.add_menu_item(menu, tr("~E~xplain this file"), ExplainFile)
        host.add_menu_item(menu, tr("~S~ummarise this file"), SummariseFile)
        host.add_menu_item(menu, tr("~C~ommand from description..."), CommandFromDescription)
        host.contribute_context_menu(Panel, add_to_panel_menu)
        try:
            # The git plugin, if it is installed: its Commit window gets *Suggest message*.
            from navigator_plugin_git import api as git_api
        except ImportError:
            return
        source = git_api.add_message_source(tr("S~u~ggest message (Assistant)..."), actions.suggest_commit_message,
                                            owner=host.name)
        host.on_close(lambda: git_api.remove_message_source(source))


def _forget() -> None:
    global PLUGIN
    PLUGIN = None
    actions.Session.allowed = False
