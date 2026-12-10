"""The editor's language servers (not DN's), built on the editor's extension API.

Nothing here is ``FileEditor``'s own: the text's place on its server is an
editor extension (:mod:`.extension`, ``navigator.lib.editor.extensions``), its
problems the text's marks, and every command a handler given to the class
(``navkit.commands.extend_class``) -- what a plugin does, so that this can
become one.  The server and the protocol are :mod:`navigator.lib.editor.lsp`'s.
"""

from __future__ import annotations

from typing import Any

#: Whether :func:`install` has run.
_INSTALLED = False


def install(editor_class: type) -> None:
    """The language server's extension, its commands on *editor_class*, and
    its entries in the editor's context menu."""
    global _INSTALLED
    if _INSTALLED:
        return
    _INSTALLED = True
    from navkit.commands import extend_class

    from navml.widgets.menu.context_menu.context_menu import contribute

    from navigator.lib.editor import extensions
    from navigator.widgets.editor.commands import (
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
    from navigator.widgets.editor.language import completing, problems, refactoring, symbols
    from navigator.widgets.editor.language.extension import NAME, LspExtension

    extensions.register(NAME, LspExtension)
    extend_class(editor_class, SwitchLanguageServer, problems.on_switch_language_server,
                 checks=problems.switch_checks)
    for command, handler in ((NextProblem, problems.on_next_problem),
                             (PreviousProblem, problems.on_previous_problem),
                             (ShowProblems, problems.on_show_problems),
                             (GotoProblem, problems.on_goto_problem)):
        extend_class(editor_class, command, handler, refusal=problems.refusal)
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
        extend_class(editor_class, command, handler, refusal=symbols.refusal)
    contribute(editor_class, context_menu)


def context_menu(editor: Any, menu: Any) -> None:
    """Editor > Language server's entries in the editor's context menu, after
    *Go to line*, greyed with their reason while the text is on no server.
    ``t~o~ols``: every letter of "Language server" is another entry's here."""
    from navkit.i18n import tr

    from navigator.widgets.editor.commands import (
        CodeActions,
        Complete,
        FindReferences,
        FormatText,
        GoBack,
        GotoDefinition,
        GotoLineNumber,
        NextProblem,
        ParameterInfo,
        PreviousProblem,
        RenameSymbol,
        ShowProblems,
        SymbolInfo,
    )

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
