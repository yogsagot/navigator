"""The editor's commands: what ``FileEditor`` and ``EditWindow`` handle."""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command

# Shared with the shell, which answers it too; named here as well for the
# key table and the menu that bind it.
from navigator.commands import AsciiTable  # noqa: F401 -- re-exported


# -- the editor ------------------------------------------------------------------
#
# ``EDITOR COMMANDS`` in ``DN.DNR`` and ``StatusDef hcEditor``: one command per
# ``cm*`` the editor answers, named after it.  The movements carry *extend*,
# which is what Shift held with the key makes of them -- DN read the shift
# state off the BIOS (``BMarking``); a key table says it with a second binding.


@dataclass(frozen=True, slots=True)
class EditorMovement(Command):
    """A cursor movement; with *extend* it drags the block's end along."""

    extend: bool = False


@dataclass(frozen=True, slots=True)
class MoveLeft(EditorMovement):
    """``cmMoveLeft``: Left, ^S."""


@dataclass(frozen=True, slots=True)
class MoveRight(EditorMovement):
    """``cmMoveRight``: Right, ^D."""


@dataclass(frozen=True, slots=True)
class MoveUp(EditorMovement):
    """``cmMoveUp``: Up, ^E."""


@dataclass(frozen=True, slots=True)
class MoveDown(EditorMovement):
    """``cmMoveDown``: Down (DN's ^X is Cut here)."""


@dataclass(frozen=True, slots=True)
class WordLeft(EditorMovement):
    """``cmWordLeft``: Ctrl+Left, ^A."""


@dataclass(frozen=True, slots=True)
class WordRight(EditorMovement):
    """``cmWordRight``: Ctrl+Right, ^F."""


@dataclass(frozen=True, slots=True)
class LineStart(EditorMovement):
    """Home: the horizontal scroll bar's minimum in DN, the line's first column."""


@dataclass(frozen=True, slots=True)
class LineEnd(EditorMovement):
    """``cmEnd``: End, after the line's last non-blank."""


@dataclass(frozen=True, slots=True)
class PageUp(EditorMovement):
    """``cmPgUp``: PgUp, ^R."""


@dataclass(frozen=True, slots=True)
class PageDown(EditorMovement):
    """``cmPgDn``: PgDn (DN's ^C is Copy here)."""


@dataclass(frozen=True, slots=True)
class ScreenTop(EditorMovement):
    """``cmCtrlHome``: Ctrl+Home, the top row on screen."""


@dataclass(frozen=True, slots=True)
class ScreenBottom(EditorMovement):
    """``cmCtrlEnd``: Ctrl+End, the bottom row on screen."""


@dataclass(frozen=True, slots=True)
class TextStart(EditorMovement):
    """Ctrl+PgUp: the first line, the column kept -- DN's vertical scroll bar set only its minimum."""


@dataclass(frozen=True, slots=True)
class TextEnd(EditorMovement):
    """Ctrl+PgDn: the last line, the column kept."""


class ScrollUp(Command):
    """``cmScrollUp``: ^W, the text one line down under a cursor that stays."""


class ScrollDown(Command):
    """``cmScrollDn``: ^Z."""


class NewLine(Command):
    """``cmEnter``: Enter, and Ctrl+Enter, which DN kept for it whatever else."""


class InsertLine(Command):
    """``cmInsLine``: ^N, a line break after the cursor, which stays."""


class TabKey(Command):
    """``cmTab``: Tab, ^I."""


class DeleteBack(Command):
    """``cmDelBackChar``: Backspace, ^H."""


class DeleteChar(Command):
    """``cmDelChar``: Del, ^G."""


class DeleteWordLeft(Command):
    """``cmDelWordLeft``: Ctrl+Backspace."""


class DeleteWordRight(Command):
    """``cmDelWordRight``: ^T."""


class DuplicateLine(Command):
    """``cmDuplicateLine``: F6, Editor > Misc > *Duplicate line* -- a copy of the
    cursor's line under it, the cursor staying put."""

    title = "Dupe"


class DeleteLine(Command):
    """``cmDeleteLine``: ^Y."""


class DeleteToEnd(Command):
    """``cmDeltoEOLN``: ^Q^Y."""


class SwitchInsert(Command):
    """``cmSwitchIns``: Ins -- insert and overwrite (DN's ^V is Paste here)."""


# DN's ``cmInsertOn``/``cmInsertOff`` and ``cmIndentOn``/``cmIndentOff`` set a
# mode rather than flip it (``MICROED.PAS:2966``, ``:3069``), and had names for
# macros alone (``MACRO.PAS``): no key, no menu, as there.


class InsertOn(Command):
    """``cmInsertOn``: insert mode, whatever it was."""


class InsertOff(Command):
    """``cmInsertOff``: overwrite mode, whatever it was."""


# ``cmCut``, ``cmCopy``, ``cmPaste`` and ``cmClear`` are the library's -- an
# input line answers them too -- and are named here for the key table and the
# menus that bind them.  ``SelectAll`` with them: a departure, since DN's
# editor had no such command.
from navml.widgets.dialog.commands import (  # noqa: E402 -- re-exported
    Clear,
    ClipboardCopy,
    ClipboardCut,
    ClipboardPaste,
    SelectAll,
)


# -- the ^K and ^Q block commands ----------------------------------------------
#
# WordStar's two-key commands, which DN's ``EDITOR COMMANDS`` kept: Ctrl+K
# then a letter, the letter with or without Ctrl.  Each named after its
# ``cm*`` in that table.


class BlockStart(Command):
    """``cmBlockStart``: ^K^B -- the block begins at the cursor."""

    title = "Block start"


class BlockEnd(Command):
    """``cmBlockEnd``: ^K^K -- the block ends at the cursor."""

    title = "Block end"


class HideBlock(Command):
    """``cmHideBlock``: ^K^H, Alt+H -- the block hidden, or shown again."""

    title = "Hide block"


class CopyBlock(Command):
    """``cmCopyBlock``: ^K^C -- a copy of the block at the cursor, marked in its place."""

    title = "Copy block"


class MoveBlock(Command):
    """``cmMoveBlock``: ^K^V -- the block moved to the cursor."""

    title = "Move block"


@dataclass(frozen=True, slots=True)
class IndentBlock(Command):
    """``cmIndentBlock``: ^K^I -- every line of the block a column further right.

    With *stop*, a tab stop's width of columns: Tab in the block, a departure.
    """

    title = "Indent"

    stop: bool = False


@dataclass(frozen=True, slots=True)
class UnindentBlock(Command):
    """``cmUnindentBlock``: ^K^U -- every line of the block a column further left, where a blank allows.

    With *stop*, up to a tab stop's width of columns: Shift+Tab, a departure.
    """

    title = "Unindent"

    stop: bool = False


class UpcaseBlock(Command):
    """``cmUpcaseBlock``: ^K^[ -- the block in upper case."""

    title = "Uppercase"


class LowcaseBlock(Command):
    """``cmLowcaseBlock``: ^K^] -- the block in lower case."""

    title = "Lowercase"


class CapitalizeBlock(Command):
    """``cmCapitalizeBlock``: ^K^\\ -- each word of the block capitalised."""

    title = "Capitalize"


class SortBlock(Command):
    """``cmSortBlock``: ^K^S, Alt+T -- the column block's lines sorted by its columns."""

    title = "Sort"


class CalcBlock(Command):
    """``cmCalcBlock``: Alt+Ins, Block > *Calculate sum* -- the column block's numbers
    added up, the sum to the clipboard.  (DN's table also gave it ^K^U, which
    ``cmUnindentBlock`` had first and its menu shows.)"""

    title = "Calculate sum"


class PrintBlock(Command):
    """``cmPrintBlock``: ^K^P, Shift+F8 -- the block to the printer."""

    title = "Print Block"


class BracketPair(Command):
    """``cmBracketPair``: Alt+Left, Alt+Right, ^Q[, ^Q^] -- the cursor to the
    bracket that pairs with the one under it."""

    title = "Bracket pair"


class StartSearch(Command):
    """``cmStartSearch``: F7, ^Q^F, Editor > Search > *Find...*."""

    title = "Search"


class Replace(Command):
    """``cmReplace``: Ctrl+F7, ^Q^A, Editor > Search > *Replace...*."""

    title = "Replace"


class ContSearch(Command):
    """``cmContSearch``: Shift+F7, Editor > Search > *Search again* -- the last search,
    its replacement included, from the cursor."""

    title = "Cont. Search"


class ReverseSearch(Command):
    """``cmReverseSearch``: Alt+F7, ^Q^R, Editor > Search > *Reversed search* -- the
    last search once the other way."""

    title = "Rev. Search"


# -- the Find bar (a departure: DN had the dialogs alone) ----------------------------


class ShowFindBar(Command):
    """Ctrl+F, Editor > Search > *Find bar*: the Find bar in the edit area's corner,
    searching as it is typed into."""

    title = "Find bar"


class ShowReplaceBar(Command):
    """Ctrl+R, Editor > Search > *Replace bar*: the Find bar with a line for the new text."""

    title = "Replace bar"


class CloseFindBar(Command):
    """Esc in the Find bar, or in the editor while it shows: the bar put away."""

    title = "Close Find bar"


class FindNext(Command):
    """Enter or F3 in the Find bar: the next match, round from the start past the last."""

    title = "Next match"


class FindPrevious(Command):
    """Shift+Enter or Shift+F3 in the Find bar: the match before, round from the end."""

    title = "Previous match"


class SwitchMatchCase(Command):
    """Alt+C in the Find bar: *Match case*."""

    title = "Match case"


class SwitchWholeWords(Command):
    """Alt+W in the Find bar: *Whole words*."""

    title = "Whole words"


class SwitchRegex(Command):
    """Alt+R in the Find bar: *Regular expression*."""

    title = "Regular expression"


class ReplaceMatch(Command):
    """Enter in the Replace bar's new text: the match found replaced, then the next found."""

    title = "Replace match"


class ReplaceMatches(Command):
    """Ctrl+Alt+Enter or Alt+A in the Replace bar: every match replaced, one undo step."""

    title = "Replace all matches"


class FJustify(Command):
    """``cmFJustify``: Alt+J, ^B^J -- the block one paragraph, justified to the margins."""

    title = "Justify"


class FRight(Command):
    """``cmFRight``: Alt+R, ^B^R -- the block one paragraph, against the right margin."""

    title = "Right"


class FLeft(Command):
    """``cmFLeft``: Alt+L, ^B^L -- the block one paragraph, from the left margin."""

    title = "Left"


class FCenter(Command):
    """``cmFCenter``: Alt+C, ^B^C -- the block one paragraph, centred between the margins."""

    title = "Center"


class LJustify(Command):
    """``cmLJustify``: the cursor's line made the block and justified to the
    margins, as ``cmFJustify`` justifies one.  No key in DN: its macros'
    ``LJustify`` (``MACRO.PAS``)."""

    title = "Justify line"


class LRight(Command):
    """``cmLRight``: the cursor's line against the right margin (DN's macros' ``LRight``)."""

    title = "Line right"


class LLeft(Command):
    """``cmLLeft``: the cursor's line from the left margin (DN's macros' ``LLeft``)."""

    title = "Line left"


class LCenter(Command):
    """``cmLCenter``: the cursor's line centred between the margins (DN's macros' ``LCenter``)."""

    title = "Center line"


class SwitchDrawMode(Command):
    """``cmSwitchDrawMode``: F4, ^Q^M, Editor > Misc > *Line Drawing* -- off, single
    lines, double lines, and off again."""

    title = "Line Drawing"
    key_title = "Draw"


class SwitchIndent(Command):
    """``cmSwitchIndent``: Editor > Options > *Autoindent* (``AutoIndent``)."""

    title = "Autoindent"


class IndentOn(Command):
    """``cmIndentOn``: autoindent on, whatever it was (macros alone)."""


class IndentOff(Command):
    """``cmIndentOff``: autoindent off, whatever it was (macros alone)."""


class SwitchBack(Command):
    """``cmSwitchBack``: Editor > Options > *Backspace indents* (``BackIndent``)."""

    title = "Backspace indents"


class SwitchTabs(Command):
    """Editor > Options > *Tab characters* (not DN's): Tab writes tab
    characters to each stop, then blanks (``FileEditor.insert_tabs``)."""

    title = "Tab characters"


class SwitchLineNumbers(Command):
    """Editor > Options > *Line numbers* (not DN's): the gutter beside the text
    (``FileEditor.line_numbers``, ``LineGutter``)."""

    title = "Line numbers"


class SwitchSoftWrap(Command):
    """Editor > Options > *Soft wrap* (not DN's): long lines shown wrapped at
    the area's edge, the text unchanged (``FileEditor.soft_wrap``)."""

    title = "Soft wrap"


class SwitchPreview(Command):
    """Editor > Options > *Split preview* (not DN's): a Markdown or HTML text
    rendered beside itself, as F3's *Markup view* shows it (``PreviewView``)."""

    title = "Split preview"


class SwitchFill(Command):
    """``cmSwitchFill``: Editor > Options > *Optimal fill* -- blanks written as tabs
    where they reach a tab stop (``OptimalFill``)."""

    title = "Optimal fill"


class SwitchHiLine(Command):
    """``cmSwitchHiLine``: Editor > Options > *Current line highlight* (``HiliteLine``)."""

    title = "Current line highlight"


class SwitchHiColumn(Command):
    """``cmSwitchHiColumn``: Editor > Options > *Current column highlight* (``HiliteColumn``)."""

    title = "Current column highlight"


class SwitchHighLight(Command):
    """``cmSwitchHighLight``: Editor > Options > *Syntax highlight* (``HiLite``)."""

    title = "Syntax highlight"


class SwitchHiddenChars(Command):
    """Editor > Options > *Show hidden characters*, View > *Hidden characters*:
    spaces, tabs and each line's own ending drawn faintly -- a departure, DN
    had no such option."""

    title = "Hidden characters"


class ChooseFileType(Command):
    """Ctrl+Shift+H: the *File type* menu as a box of its own, over the
    editor or the viewer -- a departure, DN had no such menu."""

    title = "File type"


class ChooseLineEnding(Command):
    """A click on the bottom frame's line-ending marker: LF, CRLF or CR in a
    box over it, the one chosen made every line's (:class:`SetLineEnding`).
    A departure, asked for: DN wrote each file in its own ``CR+LF``."""

    title = "Line endings"


class ChooseEncoding(Command):
    """A click on the bottom frame's encoding marker: *Reopen with encoding*
    and *Save with encoding* in a box over it.  A departure, asked for: DN's
    editor knew the screen's code page alone."""

    title = "Encoding"


@dataclass(frozen=True, slots=True)
class SetLineEnding(Command):
    """Editor > File > *Line endings*: every line's ending made *ending*
    (``lf``, ``crlf``, ``cr``), and the one new lines take -- one undo step.
    Ticked while it is the only one the text has."""

    ending: str = "lf"


@dataclass(frozen=True, slots=True)
class ReopenWithEncoding(Command):
    """Editor > File > Encoding > *Reopen with*: the text's bytes read again as
    *encoding* -- the file is not touched, and a changed text keeps its
    changes.  One undo step; ticked while it is the text's encoding."""

    encoding: str = "utf-8"


@dataclass(frozen=True, slots=True)
class SaveWithEncoding(Command):
    """Editor > File > Encoding > *Save with*: the text to be written in
    *encoding* from the next save on, refused when it has a character the
    encoding cannot write.  One undo step; ticked while it is the text's."""

    encoding: str = "utf-8"


@dataclass(frozen=True, slots=True)
class SetFileType(Command):
    """Editor > *File type* and View > *File type*: the language the
    text is coloured as, whatever ``highlight.ini`` says -- a lexer name,
    ``none``, or empty for ``highlight.ini``'s choice.  A departure: DN chose
    by mask alone.  Ticked while it is the window's."""

    file_type: str = ""


class SwitchBrackets(Command):
    """``cmSwitchBrackets``: Editor > Options > *AutoBrackets* -- ``(``, ``{`` and ``[``
    typed with their closing partner (``AutoBrackets``)."""

    title = "AutoBrackets"


class SwitchSave(Command):
    """``cmSwitchSave``: Editor > Options > *Auto wrap* -- DN's name for the switch
    that wraps a line typed past the right margin (``AutoWrap``)."""

    title = "Auto wrap"


class SwitchWrap(Command):
    """``cmSwitchWrap``: Editor > Options > *Justify on wrap* -- the line a wrap
    leaves behind widened to the margin (``AutoJustify``)."""

    title = "Justify on wrap"


class SetMargins(Command):
    """``cmSetMargins``: Editor > Paragraph > *Margins...* -- this editor's margins."""

    title = "Margins"


class GotoLineNumber(Command):
    """``cmGotoLineNumber``: Alt+G, Editor > Search > *Go to line number...*, or a
    click on the info line's line and column -- the cursor to a line asked for."""

    title = "Go to line"


class UpWord(Command):
    """``cmUpWord``: Ctrl+[, Editor > Misc > Uppercase > *Word*."""

    title = "Uppercase word"


class LowWord(Command):
    """``cmLowWord``: Ctrl+], Editor > Misc > Lowercase > *Word*."""

    title = "Lowercase word"


class CapWord(Command):
    """``cmCapWord``: Ctrl+\\, Alt+/, Editor > Misc > Capitalize > *Word*."""

    title = "Capitalize word"


class UpString(Command):
    """``cmUpString``: Ctrl+Shift+[, Editor > Misc > Uppercase > *Line*."""

    title = "Uppercase line"


class LowString(Command):
    """``cmLowString``: Ctrl+Shift+], Editor > Misc > Lowercase > *Line*."""

    title = "Lowercase line"


class CapString(Command):
    """``cmCapString``: Ctrl+Shift+\\, Editor > Misc > Capitalize > *Line*."""

    title = "Capitalize line"


class MarkWord(Command):
    """``cmMarkWord``: ^K^T -- the word at the cursor, marked."""

    title = "Mark word"


class MarkLine(Command):
    """``cmMarkLine``: ^K^L -- the cursor's line, marked."""

    title = "Mark line"


class MoveBlockStart(Command):
    """``cmMoveBlockStart``: ^Q^B -- the cursor to the block's start."""

    title = "Block start"


class MoveBlockEnd(Command):
    """``cmMoveBlockEnd``: ^Q^K -- the cursor to the block's end."""

    title = "Block end"


@dataclass(frozen=True, slots=True)
class PlaceMarker(Command):
    """``cmPlaceMarker``: ^K1 to ^K9 -- the cursor's place kept as marker *marker*."""

    title = "Place marker"

    marker: int = 1


@dataclass(frozen=True, slots=True)
class GotoMarker(Command):
    """``cmGotoMarker``: ^Q1 to ^Q9 -- the cursor to marker *marker*, centred."""

    title = "Go to marker"

    marker: int = 1


class SelectMacro(Command):
    """Ctrl+J 0: DOS Navigator's ``cmSelectMacro``, whose body was empty --
    the macros ``macros.ini`` has for this file's type, in a box, and the one
    chosen played (``navigator.lib.config.macros``)."""

    title = "Macro"


class BlockRead(Command):
    """``cmBlockRead``: ^K^R -- Editor > Edit > *Paste from...*: a file's text at the cursor, marked."""

    title = "Read block"


class BlockWrite(Command):
    """``cmBlockWrite``: ^K^W -- Editor > Edit > *Copy to...*: the block written to a file."""

    title = "Write block"


class InsertDate(Command):
    """``cmInsertDate``: ^Q^D -- Editor > Misc > *Insert date*: today's date at the cursor."""

    title = "Insert date"


class InsertTime(Command):
    """``cmInsertTime``: ^Q^T -- Editor > Misc > *Insert time*: the time now at the cursor."""

    title = "Insert time"


class SwitchBlock(Command):
    """``cmSwitchBlock``: ^B^V, Editor > Options > *Vertical blocks* -- column blocks
    or stream ones (``VertBlock``), the block marked kept and read the other way."""

    title = "Vertical blocks"
    #: DN's editor status line: ``'~F5~ Block', kbF5, cmSwitchBlock``.
    key_title = "Block"


class Undo(Command):
    """``cmUndo``: Alt+Backspace, ^Q^L."""

    title = "Undo"


class Redo(Command):
    """Shift+Alt+Backspace, Ctrl+Shift+Z: what undo took back, made again -- a
    departure, DN having had no redo (Borland's IDE had it on these keys)."""

    title = "Redo"


class LoadText(Command):
    """``cmLoadText``: F3, Editor > File > *Open...* -- another file into this window."""

    title = "Open"


class SaveTextAs(Command):
    """``cmSaveTextAs``: Shift+F2, Editor > File > *Save as...* -- the text under a new name."""

    title = "Save as"


class SaveAll(Command):
    """``cmSaveAll``: Ctrl+F2, Editor > File > *Save all* -- every editor's text saved."""

    title = "Save all"


class SaveText(Command):
    """``cmSaveText``: F2."""

    title = "Save"


# -- a project's window (a departure: DN had no projects) -------------------------


class ProjectFocus(Command):
    """Move the keyboard between a project's tree and its text."""

    title = "Project tree"


# -- language servers (not DN's) --------------------------------------------------
#
# A departure, asked for: DN's editor knew no language beyond DN.HGL's
# colours.  ``navigator.lib.editor.lsp`` talks to the server ``lsp.ini``
# names; these go through what it reported.


class SwitchLanguageServer(Command):
    """Editor > Options > *Language server*: this text opened on the server
    ``lsp.ini`` gives its name, or closed on it (``FileEditor.language_server``)."""

    title = "Language server"


class NextProblem(Command):
    """Editor > Search > *Next problem*, Alt+Down: the cursor to the start of
    the next thing the language server reported, round to the first."""

    title = "Next problem"


class PreviousProblem(Command):
    """Editor > Search > *Previous problem*, Alt+Up: the cursor to the start of
    the one before, round to the last."""

    title = "Previous problem"


class ShowProblems(Command):
    """Editor > Search > *Problems...*: what the language server reported, in a
    box; the one chosen is gone to (:class:`GotoProblem`)."""

    title = "Problems"


class GotoDefinition(Command):
    """Editor > Search > Language server > *Go to definition*, F12: where the
    language server says the name at the cursor is defined -- in this text or
    another file, opened in an editor; several, a box to choose from."""

    title = "Go to definition"


class FindReferences(Command):
    """Editor > Search > Language server > *Find references...*, Shift+F12:
    every place the language server says the name at the cursor is used, in a
    box; the one chosen is gone to."""

    title = "Find references"


class GoBack(Command):
    """Editor > Search > Language server > *Go back*, Ctrl+Alt+Left: to where
    the cursor was before the last *Go to definition* or reference taken."""

    title = "Go back"


class SymbolInfo(Command):
    """Editor > Search > Language server > *Symbol info*, Ctrl+Shift+I: what
    the language server says about the name at the cursor (``hover``), beside
    it until the next key."""

    title = "Symbol info"


class Complete(Command):
    """Editor > Search > Language server > *Complete*, Ctrl+Space: the names
    the language server offers for what is being typed, in a box that
    narrows as it is typed in; one alone goes in at once."""

    title = "Complete"


class ParameterInfo(Command):
    """Editor > Search > Language server > *Parameter info*, Ctrl+Shift+Space:
    the signature of the call the cursor is in, its current parameter set
    apart, beside the cursor -- also shown by itself after ``(`` or ``,``."""

    title = "Parameter info"


class FormatText(Command):
    """Editor > Search > Language server > *Format*, Ctrl+Alt+L: the text laid
    out as the language server lays it out -- the marked lines alone when a
    stream block is marked and the server can do part of a text."""

    title = "Format"


class RenameSymbol(Command):
    """Editor > Search > Language server > *Rename...*, Shift+F6: the name at the
    cursor renamed everywhere the language server knows it is used, in every
    file -- opened in editors, unsaved, one undo step in each."""

    title = "Rename symbol"


class CodeActions(Command):
    """Editor > Search > Language server > *Actions...*, Alt+Enter: what the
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
    "SwitchPreview",
    "ProjectFocus",
    "SelectMacro",
    "Clear",
    "ClipboardCopy",
    "ClipboardCut",
    "ClipboardPaste",
    "SelectAll",
    "EditorMovement",
    "SwitchHiColumn",
    "SwitchHiLine",
    "SwitchHighLight",
    "SwitchHiddenChars",
    "SetFileType",
    "ChooseFileType",
    "ChooseLineEnding",
    "ChooseEncoding",
    "SetLineEnding",
    "ReopenWithEncoding",
    "SaveWithEncoding",
    "SwitchFill",
    "SwitchTabs",
    "SwitchLineNumbers",
    "SwitchSoftWrap",
    "CapString",
    "CapWord",
    "LowString",
    "LowWord",
    "UpString",
    "UpWord",
    "DuplicateLine",
    "SwitchDrawMode",
    "SwitchBack",
    "SwitchIndent",
    "IndentOn",
    "IndentOff",
    "SwitchBrackets",
    "SwitchSave",
    "SwitchWrap",
    "FCenter",
    "FJustify",
    "FLeft",
    "FRight",
    "LCenter",
    "LJustify",
    "LLeft",
    "LRight",
    "SetMargins",
    "ContSearch",
    "Replace",
    "ReverseSearch",
    "StartSearch",
    "ShowFindBar",
    "ShowReplaceBar",
    "CloseFindBar",
    "FindNext",
    "FindPrevious",
    "SwitchMatchCase",
    "SwitchWholeWords",
    "SwitchRegex",
    "ReplaceMatch",
    "ReplaceMatches",
    "SaveAll",
    "LoadText",
    "SaveTextAs",
    "AsciiTable",
    "GotoLineNumber",
    "BracketPair",
    "PrintBlock",
    "CalcBlock",
    "SortBlock",
    "GotoMarker",
    "PlaceMarker",
    "InsertDate",
    "BlockRead",
    "BlockWrite",
    "InsertTime",
    "BlockStart",
    "BlockEnd",
    "HideBlock",
    "CopyBlock",
    "MoveBlock",
    "IndentBlock",
    "UnindentBlock",
    "UpcaseBlock",
    "LowcaseBlock",
    "CapitalizeBlock",
    "MarkWord",
    "MarkLine",
    "MoveBlockStart",
    "MoveBlockEnd",
    "SwitchBlock",
    "MoveLeft",
    "MoveRight",
    "MoveUp",
    "MoveDown",
    "WordLeft",
    "WordRight",
    "LineStart",
    "LineEnd",
    "PageUp",
    "PageDown",
    "ScreenTop",
    "ScreenBottom",
    "TextStart",
    "TextEnd",
    "ScrollUp",
    "ScrollDown",
    "NewLine",
    "InsertLine",
    "TabKey",
    "DeleteBack",
    "DeleteChar",
    "DeleteWordLeft",
    "DeleteWordRight",
    "DeleteLine",
    "DeleteToEnd",
    "SwitchInsert",
    "InsertOn",
    "InsertOff",
    "Undo",
    "Redo",
    "SaveText",
]
