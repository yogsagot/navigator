"""The language server plugin's commands (not DN's).

A departure, asked for: DN's editor knew no language beyond DN.HGL's colours.
Navigator's own commands until 2026-12-11, their names kept: each is run by the
editor (``FileEditor``) through ``Host.register_widget_command``.
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command


class SwitchLanguageServer(Command):
    """Editor > Options > *Language server*: this text opened on the server
    ``lsp.ini`` gives its name, or closed on it (``navigator_plugin_lsp.extension.switched``)."""

    title = "Language server"


class NextProblem(Command):
    """Editor > Language server > *Next problem*, Alt+Down: the cursor to the start of
    the next thing the language server reported, round to the first."""

    title = "Next problem"


class PreviousProblem(Command):
    """Editor > Language server > *Previous problem*, Alt+Up: the cursor to the start of
    the one before, round to the last."""

    title = "Previous problem"


class ShowProblems(Command):
    """Editor > Language server > *Problems...*, Ctrl+Alt+P: what the language server reported, in a
    box; the one chosen is gone to (:class:`GotoProblem`)."""

    title = "Problems"


class GotoDefinition(Command):
    """Editor > Language server > *Go to definition*, F12: where the
    language server says the name at the cursor is defined -- in this text or
    another file, opened in an editor; several, a box to choose from."""

    title = "Go to definition"


class FindReferences(Command):
    """Editor > Language server > *Find references...*, Shift+F12:
    every place the language server says the name at the cursor is used, in a
    box; the one chosen is gone to."""

    title = "Find references"


class GoBack(Command):
    """Editor > Language server > *Go back*, Ctrl+Alt+Left: to where
    the cursor was before the last *Go to definition* or reference taken."""

    title = "Go back"


class SymbolInfo(Command):
    """Editor > Language server > *Symbol info*, Ctrl+Shift+I: what
    the language server says about the name at the cursor (``hover``), beside
    it until the next key."""

    title = "Symbol info"


class Complete(Command):
    """Editor > Language server > *Complete*, Ctrl+Space: the names
    the language server offers for what is being typed, in a box that
    narrows as it is typed in; one alone goes in at once."""

    title = "Complete"


class ParameterInfo(Command):
    """Editor > Language server > *Parameter info*, Ctrl+Shift+Space:
    the signature of the call the cursor is in, its current parameter set
    apart, beside the cursor -- also shown by itself after ``(`` or ``,``."""

    title = "Parameter info"


class FormatText(Command):
    """Editor > Language server > *Format*, Ctrl+Alt+L: the text laid
    out as the language server lays it out -- the marked lines alone when a
    stream block is marked and the server can do part of a text."""

    title = "Format"


class RenameSymbol(Command):
    """Editor > Language server > *Rename...*, Shift+F6: the name at the
    cursor renamed everywhere the language server knows it is used, in every
    file -- opened in editors, unsaved, one undo step in each."""

    title = "Rename symbol"


class CodeActions(Command):
    """Editor > Language server > *Actions...*, Alt+Enter: what the
    language server offers to do at the cursor or with the block -- fix a
    problem, organise imports -- in a box; the one chosen is done."""

    title = "Code actions"


@dataclass(frozen=True, slots=True)
class GotoLocation(Command):
    """The place *index* of those a definition or references box offers
    (``FileEditor._offered``)."""

    index: int = 0


@dataclass(frozen=True, slots=True)
class GotoProblem(Command):
    """The cursor to problem *index* (``FileEditor.problems``): an entry of the
    box :class:`ShowProblems` opens."""

    index: int = 0


__all__ = [
    "SwitchLanguageServer",
    "NextProblem",
    "PreviousProblem",
    "ShowProblems",
    "GotoDefinition",
    "FindReferences",
    "GoBack",
    "SymbolInfo",
    "Complete",
    "ParameterInfo",
    "FormatText",
    "RenameSymbol",
    "CodeActions",
    "GotoLocation",
    "GotoProblem",
]
