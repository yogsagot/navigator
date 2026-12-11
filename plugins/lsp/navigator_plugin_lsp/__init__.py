"""Language servers for Navigator's editor: what a language's server says of a text, and what it knows of its names.

A plugin (``plugin.toml``'s entry is :class:`LspPlugin`): with *Editor > Options >
Language server* on, the text is opened on the server ``lsp.ini`` names for it
(:mod:`.extension`, :mod:`.sync`, over :mod:`.client`), its problems underlined
and gone through (:mod:`.problems`), its names' definitions, uses and
documentation asked for (:mod:`.symbols`), completed (:mod:`.completing`),
formatted, renamed and acted on (:mod:`.refactoring`).  Navigator's own until
2026-12-11, built on the editor's extension API alone: an editor extension, its
problems the text's marks, every command run by ``FileEditor``
(``Host.register_widget_command``).  Its menus and ``lsp.ini`` keep their
places, its commands their names.
"""

from __future__ import annotations

from typing import Any

from navkit.commands import Command
from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_lsp import completing, config, extension, problems, refactoring, servers, symbols
from navigator_plugin_lsp.commands import (
    CodeActions,
    Complete,
    FindReferences,
    FormatText,
    GoBack,
    GotoDefinition,
    GotoLocation,
    GotoProblem,
    NextProblem,
    ParameterInfo,
    PreviousProblem,
    RenameSymbol,
    ShowProblems,
    SwitchLanguageServer,
    SymbolInfo,
)
from navigator_plugin_lsp.settings import LspData

#: The keys, as they were in the editor's own table: the diff window's for the
#: problems; VS Code's F12 and Shift+F12, JetBrains' Ctrl+Alt+Left for back;
#: Ctrl+Shift+I *info* (Ctrl+Q being the WordStar presets' chord); every
#: editor's Ctrl+Space and VS Code's Ctrl+Shift+Space; JetBrains' Reformat
#: Code, Rename and Show Context Actions.  The Ctrl+Shift ones need the kitty
#: keyboard protocol; the menu reaches them anywhere.
KEYS = {
    "alt+down": NextProblem,
    "alt+up": PreviousProblem,
    "ctrl+alt+p": ShowProblems,
    "f12": GotoDefinition,
    "shift+f12": FindReferences,
    "ctrl+alt+left": GoBack,
    "ctrl+shift+i": SymbolInfo,
    "ctrl+space": Complete,
    "ctrl+shift+space": ParameterInfo,
    "ctrl+alt+l": FormatText,
    "shift+f6": RenameSymbol,
    "alt+enter": CodeActions,
}


class EditLSP(Command):
    """Options > Language servers file edit: ``lsp.ini`` in an editor, written from its template first.
    Navigator's own until 2026-12-11, its name kept."""

    title = "Language Servers File"


async def edit_lsp(app: Any, command: EditLSP) -> None:
    """``lsp.ini`` in an editor, as Options' other association files are (``Shell.edit_associations``)."""
    app.shell.spawn(app.shell.edit_associations(config.LSP))


def context_menu(editor: Any, menu: Any) -> None:
    """Editor > Language server's entries in the editor's context menu, after
    *Go to line*, greyed with their reason while the text is on no server.
    ``t~o~ols``: every letter of "Language server" is another entry's here."""
    from navigator.widgets.editor.commands import GotoLineNumber

    server = menu.add_submenu(tr("Language server t~o~ols"), after=GotoLineNumber)
    server.add_item(tr("Go to ~d~efinition"), GotoDefinition)
    server.add_item(tr("Find ~r~eferences..."), FindReferences)
    server.add_item(tr("Go ~b~ack"), GoBack)
    server.add_item(tr("Symbol ~i~nfo"), SymbolInfo)
    server.add_line()
    server.add_item(tr("Re~n~ame..."), RenameSymbol)
    server.add_item(tr("~A~ctions..."), CodeActions)
    server.add_item(tr("~F~ormat"), FormatText)
    server.add_line()
    server.add_item(tr("~C~omplete"), Complete)
    server.add_item(tr("Para~m~eter info"), ParameterInfo)
    server.add_line()
    server.add_item(tr("Ne~x~t problem"), NextProblem)
    server.add_item(tr("~P~revious problem"), PreviousProblem)
    server.add_item(tr("Probl~e~ms..."), ShowProblems)


def editor_menu(window: Any, host: Any) -> None:
    """*Editor > Language server*, between Search and Paragraph, and *Editor >
    Options > Language server* after *Line numbers*: where they were when they
    were Navigator's.  A caption of the submenu's own, not Options' switch's:
    one translation could not keep clear of both menus' letters (``v``: Clear
    has ``l`` here)."""
    from navigator.widgets.editor.commands import SwitchLineNumbers

    menu = host.add_menu_submenu(window.edit_menu, tr("Language ser~v~er"), before=window.edit_menu_paragraph,
                                 in_place=True)
    for entry in (
        (tr("Ne~x~t problem"), NextProblem, "Alt-Down", tr("Go to the next thing the language server reported")),
        (tr("~P~revious problem"), PreviousProblem, "Alt-Up",
         tr("Go to the thing the language server reported before the cursor")),
        (tr("Probl~e~ms..."), ShowProblems, "Ctrl-Alt-P",
         tr("Everything the language server reported, to choose one to go to")),
        None,
        (tr("Go to ~d~efinition"), GotoDefinition, "F12", tr("Go to where the name at the cursor is defined")),
        (tr("Find ~r~eferences..."), FindReferences, "Shift-F12",
         tr("Every place the name at the cursor is used, to choose one to go to")),
        (tr("Go ~b~ack"), GoBack, "Ctrl-Alt-Left", tr("Back to where the last definition or reference was gone to from")),
        (tr("Symbol ~i~nfo"), SymbolInfo, "Ctrl-Shift-I", tr("What the language server says about the name at the cursor")),
        None,
        (tr("~C~omplete"), Complete, "Ctrl-Space", tr("The names the language server offers for what is being typed")),
        (tr("Para~m~eter info"), ParameterInfo, "Ctrl-Shift-Space",
         tr("The signature of the call the cursor is in, its current parameter set apart")),
        None,
        (tr("~F~ormat"), FormatText, "Ctrl-Alt-L",
         tr("Lay the text out as the language server does; with a block marked, its lines")),
        (tr("Re~n~ame..."), RenameSymbol, "Shift-F6",
         tr("Rename the name at the cursor everywhere it is used, in every file")),
        (tr("~A~ctions..."), CodeActions, "Alt-Enter",
         tr("What the language server offers to do here: fix a problem, tidy the imports")),
    ):
        if entry is None:
            menu.add_line()
            continue
        caption, command, key, tooltip = entry
        item = menu.add_item(caption, command, key)
        item.tooltip = tooltip
    switch = host.add_menu_item(window.edit_menu_options, tr("Lan~g~uage server"), SwitchLanguageServer,
                                after=SwitchLineNumbers, in_place=True)
    switch.tooltip = tr("Open the text on the language server lsp.ini names for it")


class LspPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the extension, its commands and keys, the menus, ``lsp.ini`` and
    the settings."""

    def register(self) -> None:
        from navigator.widgets.editor.file_editor.file_editor import FileEditor

        from navigator_plugin_lsp.settings_page import LspSettingsPage

        host = self.host
        host.register_section(LspData)
        host.register_settings_page("settings", LspSettingsPage, LspData.name)
        host.register_config_file(config.LSP, config.TEMPLATE)
        extension.NAME = host.register_editor_extension("", extension.LspExtension)
        host.register_widget_command(FileEditor, SwitchLanguageServer, problems.on_switch_language_server,
                                     checks=problems.switch_checks)
        for command, handler in ((NextProblem, problems.on_next_problem),
                                 (PreviousProblem, problems.on_previous_problem),
                                 (ShowProblems, problems.on_show_problems),
                                 (GotoProblem, problems.on_goto_problem)):
            host.register_widget_command(FileEditor, command, handler, refusal=problems.refusal)
        for command, handler in ((GotoDefinition, symbols.on_goto_definition),
                                 (FindReferences, symbols.on_find_references),
                                 (SymbolInfo, symbols.on_symbol_info),
                                 (GoBack, symbols.on_go_back),
                                 (GotoLocation, symbols.on_goto_location),
                                 (Complete, completing.on_complete),
                                 (ParameterInfo, completing.on_parameter_info),
                                 (FormatText, refactoring.on_format_text),
                                 (RenameSymbol, refactoring.on_rename_symbol),
                                 (CodeActions, refactoring.on_code_actions)):
            host.register_widget_command(FileEditor, command, handler, refusal=symbols.refusal)
        host.register_keys(FileEditor, KEYS)
        host.register_command(EditLSP, edit_lsp)
        host.contribute_context_menu(FileEditor, context_menu, in_place=True)

    async def start(self, app: Any) -> None:
        from navigator.widgets.editor.edit_window import EditWindow
        from navigator.widgets.shell.commands import EditMacros

        host = self.host
        host.each_window(EditWindow, lambda window: editor_menu(window, host))
        # Options > Language servers file edit, where it was: after Macro file edit.
        item = host.add_menu_item(app.shell.menu.options, tr("Lang~u~age servers file edit..."), EditLSP,
                                  after=EditMacros, in_place=True)
        item.help_topic = f"{host.help_prefix}/README.md"
        item.tooltip = tr("Edit lsp.ini: which language server the editor uses for which file")

    async def stop(self, app: Any) -> None:
        # Every server told to shut down, then to exit.
        await servers.shutdown()


__all__ = ["EditLSP", "KEYS", "LspPlugin"]
