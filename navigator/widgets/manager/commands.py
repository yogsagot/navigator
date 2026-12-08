"""The file manager's commands: what ``Manager`` handles, and DOS Navigator's
panel keys that nothing handles yet.

The key bar commands carry DOS Navigator's own captions as their titles --
the file panel's status line, ``StatusDef hcFilePanel`` in ``DN.DNR`` --
because the key bar is where they are read.  A command nobody handles is a
disabled one, so the key bar shows the unwritten ones in the status line's
*Disabled* colour until they exist.  That is the original behaving as it did
whenever a command was unavailable, not a placeholder look.  ``Rescan`` is the
tree window's Ctrl+R too.
"""

from __future__ import annotations

from dataclasses import dataclass

from navkit.commands import Command

# Shared with the editor, which answers it too; named here as well for the
# key table and the menu that bind it.
from navigator.commands import PrintFile  # noqa: F401 -- re-exported


class UserMenu(Command):
    """F2, Utilities > *User menu*: ``cmUserMenu``, DN's ``ExecUserMenu`` -- the ``menu.ini`` box."""
    title = "User"


class View(Command):
    """F3: ``cmFileView``, the file at the cursor in a viewer window."""
    title = "View"


class OpenWith(Command):
    """File > *Open with*: the file at the cursor in one of the desktop's
    applications for its type, chosen from a box (``gio`` or KIO).  Not DN's."""

    title = "Open with"


class AlternateView(Command):
    """Alt+F3, File > Alternate view: DOS Navigator's ``cmIntFileView`` --
    the viewer *Internal viewer* does not pick: ``viewers.ini``'s, or the
    window."""


class ViewAsText(Command):
    """File > View > As Text: ``cmViewText``, the viewer opened in text mode."""


class ViewAsHex(Command):
    """File > View > As Hex: ``cmViewHex``, the viewer opened in hex mode."""


class ViewAsDataBase(Command):
    """File > View > As DataBase: ``cmViewDBF``, the dBase viewer."""


class ViewAsSpreadsheet(Command):
    """File > View > As Spreadsheet: DN's *View as Spreadsheet*, which opened
    its own ``.WKZ`` (``TCalcWindow``); here a CSV or TSV file in the database
    window, as the dBase and SQLite viewers show theirs -- view-only."""


class Edit(Command):
    """F4: ``cmEditFile``, the file at the cursor in an editor window."""
    title = "Edit"


class AlternateEdit(Command):
    """Alt+F4 (and Ctrl+K, not DN's: many window managers close the terminal
    on Alt+F4), File > Alternate edit: DOS Navigator's ``cmIntFileEdit``, as
    :class:`AlternateView` for the editor -- but with *Internal editor* on and
    nothing in ``editors.ini``, a box of the console editors installed, run in
    a window of their own (a departure: DN's was the editor window, F4's)."""


class Copy(Command):
    """F5: ``cmCopyFiles``, the selection copied after the Copy dialog asks where."""
    title = "Copy"


class RenameMove(Command):
    """F6: ``cmMoveFiles``, the selection renamed or moved: the Copy dialog with *Remove source* ticked."""
    title = "Ren"


class MakeLink(Command):
    """Shift+F5: a symbolic link to each selected entry.  A departure.

    DOS Navigator had no such command -- DOS had no links -- and the key was
    ``cmPanelLongCopy``'s, *Split/combine*, which spread a file too big for
    one floppy across several and is not ported.
    """

    title = "SymLnk"


class EditLinkTarget(Command):
    """File > Symlink > Edit link target: what the selected links point at,
    one link's in a line, several changed by one replacement.  A departure,
    as Shift+F5 is: DOS had no links.  Not bound: the key is the user's."""


class LinkRelative(Command):
    """File > Symlink > Make relative: each selected link's absolute target
    rewritten relative to the link's directory, reaching the same file.
    A departure; not bound."""


class LinkAbsolute(Command):
    """File > Symlink > Make absolute: each selected link's relative target
    rewritten as the absolute path it reaches.  A departure; not bound."""


class SelectBrokenLinks(Command):
    """File > Symlink > Select broken links: tag every link in the panel that
    points nowhere -- the ones the ``!`` mark and the *Broken link* colour
    show.  A departure; not bound."""


class SelectBadNames(Command):
    """File > Rename tools > Select bad names: tag every name in the panel
    that is not UTF-8, is not in NFC, holds a control character, or differs
    from another only by case (:func:`navigator.lib.file_ops.multirename.faults`,
    ``case_clashes``) -- what Multi-rename's *Clean up names* fixes.  A
    departure, asked for; not bound."""


class ShowHardLinks(Command):
    """File > Links > Show hard links: every name the file at the cursor has,
    found on its file system (:mod:`navigator.lib.file_ops.hardlinks`) and put
    in the panel as a *Links:* listing.  A departure, asked for: DOS had no
    hard links.  Not bound."""


class ChangeAttributes(Command):
    """Alt+E: *File Attributes*, DN's ``cmSetFAttr``, read for Linux.

    The mode bits, owner, group and modification time of the selection -- a
    departure in what it edits, since DN's were the four DOS attributes.
    On the key bar's Alt row, which ``StatusDef hcFilePanel``'s never was --
    and which, at 80 columns, now closes before *Exit*.
    """

    title = "Attr"


class MakeDirectory(Command):
    """F7: ``cmPanelMkDir``, a new directory in the active panel's, or under the tree's cursor."""
    title = "MkDir"


@dataclass(frozen=True, slots=True)
class Delete(Command):
    """F8, ``cmPanelErase``: the selection, after the Delete dialog asks.

    Del too, DN's ``fmoDelErase``, on by default, which erased only while
    ``CmdLine.Str`` was empty.  *by_key* is that Del, as it is for
    :class:`GoParent`'s Backspace: with text on the line it steps aside and
    the key deletes a character there.
    """

    title = "Del"
    by_key: bool = False


class SwitchPanel(Command):
    """Tab: move the keyboard to the other panel."""


class Rescan(Command):
    """Ctrl+R: read the active panel's directory again."""

    title = "Re-read"


@dataclass(frozen=True, slots=True)
class ChangeDirectory(Command):
    """Alt+T: choose a directory from a tree, and send the active panel there.

    DOS Navigator's ``cmChangeDir``, Panel > Change directory.  Untitled, as
    ``StatusDef hcFilePanel`` left Alt-T off its Alt row.  *search* is what a
    panel's quick search had typed when ``\\`` sent it here: the tree's own
    search starts from it, as DN replayed the letters into the box.
    """

    search: str = ""


class HideLeft(Command):
    """Ctrl+F1: hide the left side of the file manager, or show it again.

    DOS Navigator's ``cmHideLeft``, Manager > Show/hide left panel.  Untitled,
    as ``StatusDef hcFilePanel`` left Ctrl-F1 off its Ctrl row.
    """


class HideRight(Command):
    """Ctrl+F2: hide the right side of the file manager, or show it again.

    DOS Navigator's ``cmHideRight``, Manager > Show/hide right panel.
    """


class SwapPanels(Command):
    """Ctrl+U: the two sides change places.

    DOS Navigator's ``cmSwapPanels``, Manager > Swap panels.
    """


class ToggleMiller(Command):
    """Alt+F12: the file manager's two panels become Miller columns, or back.

    Not DOS Navigator's -- a departure, asked for: Finder's column browser
    (``navigator/widgets/manager/miller``).  Manager > Miller columns.
    """


class EqualizePanels(Command):
    """Alt+=: the passive panel goes to the active panel's directory.

    Not DOS Navigator's -- 1.51 had no such command, a departure; Midnight
    Commander's ``Alt+I`` (*Sync panels*), on a free key since Alt+I is the
    footer here.  Panel > Other panel > Same directory in other panel.
    """


class HideInactive(Command):
    """Ctrl+P: hide the side without the keyboard, or show it again.

    DOS Navigator's ``cmSwitchOther``, Manager > Show/hide inactive panel.
    """


class GoToTreeDirectory(Command):
    """The Ctrl+T tree's right-click *Go to directory*: what Enter in it does,
    the active panel to the directory at the cursor.  Not bound: Enter is the
    tree's own (``TreeView.choose``)."""

    title = "Go to directory"


class ToggleTree(Command):
    """Ctrl+T: the passive panel becomes a directory tree, or a panel again.

    DOS Navigator's ``cmDirTree``, Manager > Directory tree.
    """

    title = "Tree"


# The file panel's modifier rows: the ``-`` (Alt), ``+`` (Ctrl) and ``:``
# (Shift) items of ``StatusDef hcFilePanel``, each titled as the original
# captioned it and none handled yet, so the key bar shows them greyed while the
# modifier is held.  The DOS Navigator command each stands for is named beside
# it.


class SortBy(Command):
    """Alt+B, ``cmSortBy``."""

    title = "Sort"


class ChangeDrive(Command):
    """Alt+C, ``cmChangeDrive``: the bookmarks, for the active panel.

    DOS Navigator's drive letters; ``navigator/lib/config/bookmarks.py`` has the
    departure.
    """

    title = "Drive"


@dataclass(frozen=True, slots=True)
class ChangeLeft(Command):
    """Alt+F1, ``cmChangeLeft``: the bookmarks, for the left panel.

    Untitled, as ``StatusDef hcFilePanel`` left Alt-F1 off its Alt row.
    *focus*: the keyboard goes to the side changed -- Alt+Shift+F1, as
    ``ChangeDrvLeft`` selected it only with Shift held.
    """

    focus: bool = False


@dataclass(frozen=True, slots=True)
class ChangeRight(Command):
    """Alt+F2, ``cmChangeRight``: the bookmarks, for the right panel; *focus*
    as :class:`ChangeLeft`'s (Alt+Shift+F2)."""

    focus: bool = False


class PanelSetup(Command):
    """Alt+S, ``cmPanelSetup``."""

    title = "Setup"


class RememberDirectory(Command):
    """Panel > *Remember for this directory*: the active panel's directory
    keeps the sort order, view, columns and file mask it is shown with -- a
    box asks whether those below do too -- or, ticked, forgets them.

    Not DN's, which remembered nothing per directory
    (``navigator/lib/config/directory_settings.py``); greyed while File
    Manager Setup's *Remember directory settings* is *Off*.
    """


class RememberedDirectories(Command):
    """Panel > *Remembered directories*: every directory with its own
    settings in a box; Enter goes there, Del forgets one."""


class MakeList(Command):
    """Alt+L, ``cmMakeList``."""

    title = "List"


class FastRename(Command):
    """Alt+F6, ``cmFastRename``."""

    title = "Ren"


class QuickRename(Command):
    """Shift+F6, File > Quick rename: one entry's new name, asked in a box.

    A departure, asked for: Alt+F6's rename without the in-place line, for
    the menu -- and none of F6's *Rename/Move* (targets, masks, modes).
    Enabled while the selection is one entry.
    """

    title = "Ren"


class FindFile(Command):
    """Alt+F7, ``cmFindFile``."""

    title = "Find"


class ReplaceInFiles(Command):
    """Alt+Shift+F7, File > Replace in files: Find File's search, the text
    replaced in each file found, asked file by file.

    A departure, asked for: DOS Navigator had no such command
    (:mod:`navigator.lib.file_ops.filereplace`).  Not Ctrl+Alt+F7, which
    the desktop takes to switch virtual terminals.
    """

    title = "Repl"


class Calculator(Command):
    """Ctrl+F6, ``cmCalculator``."""

    title = "Calc"


class DiskInfo(Command):
    """Ctrl+L, ``cmDiskInfo``."""

    title = "Info"


class QuickView(Command):
    """Ctrl+Q, ``cmQuickView``."""

    title = "Preview"


@dataclass(frozen=True, slots=True)
class ToggleMark(Command):
    """Insert: tag the file under the cursor, or untag it, and step down.

    DN handled ``kbIns`` in ``TFilePanel.HandleEvent`` rather than through a
    command; it is one here so the key lives in a key table like the rest.
    *by_key* says the Ins key sent it: with text on the command line the key
    is the line's, toggling its overwrite mode (DN's ``kbIns`` in
    ``TCommandLine``; DN's panel took Ins first, so there ^V did it).
    """

    by_key: bool = False


@dataclass(frozen=True, slots=True)
class GoParent(Command):
    """Ctrl+PgUp, ``_CtrlPgUp``: the parent directory, the cursor on the one
    just left.

    Backspace too, DN's ``kbBack`` under ``fmoBackGoesBack``, which ran
    ``_CtrlPgUp`` when ``CmdLine.Str`` was empty or Shift was held
    (``ShiftState and 3 <> 0``) and otherwise left the key to the command
    line.  *by_key* is that Backspace, as it is for :class:`SelectGroup`:
    with text on the line it steps aside.  Ctrl+PgUp and Shift+Backspace never
    do.  *backspace* is Shift+Backspace: File Manager Setup's *BS upper dir*
    gates it as it gates Backspace (``fmoBackGoesBack``, which DN's Shift test
    sat inside); Ctrl+PgUp alone goes up whatever that says.
    """

    by_key: bool = False
    backspace: bool = False


class EnterWithoutArchive(Command):
    """Shift+Enter in a panel: Enter on a file without the archive test --
    DN's ``(Event.KeyCode = kbEnter) and (ShiftState and 3 = 0)`` before
    ``ArcViewer`` -- so an archive (or a disk image) is run or opened as a
    file, never entered.  In a *Find:* listing, ``cmChangeInactive``.
    Untitled, as no status line captioned it.
    """


class GoRoot(Command):
    """Ctrl+\\, DN's ``kbCtrlBSlsh``: ``Drive^.ChangeRoot`` -- the root of
    the drive the panel is on (an archive's own, staying inside it; a *Find:*
    listing's disk, leaving it), the cursor on the first entry
    (``ScrollBar^.SetValue(0)``).  Untitled: no status line captioned it.
    """


class GoInto(Command):
    """Ctrl+PgDn, DN's ``_CtrlPgDn``: the counterpart of :class:`GoParent`
    -- into the directory at the cursor, up from ``..``, to a *Find:*
    listing's entry.  On a file, which DN's left alone, it opens the file as
    an archive whatever its name (:class:`OpenArchive`, a departure): the
    way into an AppImage, which Enter runs."""


@dataclass(frozen=True, slots=True)
class ScrollNames(Command):
    """Left and Right in the simple and the detailed modes: scroll every name
    in the active panel a cell along, so a name cut short can be read to its
    end.  Not DN's -- its names were 8.3 and always fitted.

    *step* is -1 for Left and 1 for Right.  Like Backspace's
    :class:`GoParent`, the key steps aside while the command line has text,
    and it does when there is nothing to scroll that way, so the caret moves.
    """

    step: int = 1


@dataclass(frozen=True, slots=True)
class MoveSeparator(Command):
    """Alt+Left and Alt+Right: the divider between the two sides a column along.

    DOS Navigator's ``kbAltLeft``/``kbAltRight`` in ``TDoubleWindow.HandleCommand``,
    which moved the ``TSeparator``; no ``cm*`` of its own.  *step* is -1 for
    Left and 1 for Right.  Nothing happens while a side is hidden.
    """

    step: int = 1


@dataclass(frozen=True, slots=True)
class SelectGroup(Command):
    """Gray ``+``, ``cmPanelSelect``: tag every file a mask matches.

    *invert* is Shift held, which opened DN's dialog with *Except mask*
    already ticked (``SelectFiles``'s ``XORs``).  *by_key* says the Gray key
    sent it rather than the menu: the key is also a character, and with text
    on the command line it types there instead (a departure -- DN's panel
    always took it).
    """

    invert: bool = False
    by_key: bool = False


@dataclass(frozen=True, slots=True)
class SelectSimilar(Command):
    """Alt/Ctrl + Gray ``+``: tag every entry like the one at the cursor --
    DN's ``SelectExt`` and ``SelecType``; :class:`UnselectSimilar` is Gray ``-``.

    *by* is ``"name"`` (Alt+Gray±, ``SelectExt(S, 1, 8)``: the same name, any
    extension; *invert*, Alt+Shift, a different one), ``"type"`` (Ctrl+Gray±,
    ``SelecType``: the same highlight group, a directory's every directory)
    or ``"extension"`` (Ctrl+Shift+Gray±, ``SelectExt(S, 10, 3)``).
    Directories count, as DN's ``Sel`` passed none over; ``..`` never does.
    Untitled: no status line captioned them.
    """

    by: str = "name"
    invert: bool = False


@dataclass(frozen=True, slots=True)
class UnselectSimilar(Command):
    """Alt/Ctrl + Gray ``-``: untag every entry like the one at the cursor;
    the fields are :class:`SelectSimilar`'s."""

    by: str = "name"
    invert: bool = False


@dataclass(frozen=True, slots=True)
class UnselectGroup(Command):
    """Gray ``-``, ``cmPanelUnselect``: untag everything a mask matches.

    The fields are :class:`SelectGroup`'s.
    """

    invert: bool = False
    by_key: bool = False


@dataclass(frozen=True, slots=True)
class InvertSelection(Command):
    """Gray ``*``, ``cmPanelInvertSel``: tag what is untagged, and untag the rest.

    *directories* is Ctrl held (``kbCtrlGAst``), which took directories in
    too; the plain key and the menu leave them as they are.  *by_key* is
    :class:`SelectGroup`'s.
    """

    directories: bool = False
    by_key: bool = False


class SelectAll(Command):
    """Ctrl+A: tag every file and directory in the panel, ``..`` aside.

    A departure, asked for: DN had none, Ctrl+Gray ``*`` inverting the
    directories too being the nearest -- which untags what was tagged, and
    a terminal without the kitty protocol may not send it at all.
    """


class ToggleShowMode(Command):
    """Ctrl+Y, ``cmToggleShowMode``."""

    title = "Show"


class CountLength(Command):
    """Alt+G: the bytes under the directory at the cursor and the tagged ones.

    DOS Navigator's ``cmCountLen``, Panel > Count directory length.
    """


class UuEncode(Command):
    """Ctrl+F7, File > Encoding > UU Encode: the file at the cursor, UU-encoded.

    DOS Navigator's ``cmUUEncodeFile`` (``UuEncode``, UUCODE.PAS).
    """


class UuDecode(Command):
    """Ctrl+F8, File > Encoding > UU Decode: the files UU-encoded in the file at the cursor.

    DOS Navigator's ``cmUUDecodeFile`` (``UuDecode``, UUCODE.PAS).
    """


class SplitCombine(Command):
    """File > Split/combine: the file at the cursor cut into ``NAME.001``,
    ``NAME.002`` ... of a given size -- or, on a part or the set's
    ``NAME.crc``, the set put back together.

    DOS Navigator's ``cmPanelLongCopy`` (``LongCopy``, FBB.PAS).  **Departures**
    (:mod:`navigator.lib.file_ops.splitfile`): by a size asked for, not where
    a floppy filled; ``.001`` parts and Total Commander's ``.crc``, not ``.D01``
    with a header; and not bound -- DN's Shift+F5 is *Create symlink*'s -- so
    the key is the user's to give.
    """


class CalculateChecksums(Command):
    """File > Encoding > Checksums > Calculate: the tagged files' digests, in one list or
    a list beside each (:mod:`navigator.lib.file_ops.checksum`).

    **A departure**, asked for: DOS Navigator had no checksums, so there is
    no ``cm*`` to name it after.  Not bound: the key is the user's to give.
    """


class VerifyChecksums(Command):
    """File > Encoding > Checksums > Verify: the files the tagged lists -- or the one at
    the cursor -- name, hashed again and checked.

    **A departure**, asked for, as :class:`CalculateChecksums` is.  Not bound.
    """


class EncryptFiles(Command):
    """File > Encoding > Encryption > Encrypt: the tagged files -- a tagged directory's to
    the bottom -- encrypted by gpg or age, each beside itself
    (:mod:`navigator.lib.file_ops.encrypt`).

    **A departure**, asked for: DOS Navigator encrypted nothing, so there is
    no ``cm*`` to name it after.  Not bound: the key is the user's to give.
    """


class DecryptFiles(Command):
    """File > Encoding > Encryption > Decrypt: the tagged encrypted files -- or the one at
    the cursor -- decrypted beside themselves, the passphrase asked only when
    one is wanted.

    **A departure**, asked for, as :class:`EncryptFiles` is.  Not bound.
    """


class ConvertText(Command):
    """File > Encoding > Convert text: the tagged text files -- a tagged
    directory's to the bottom, or the one at the cursor -- written again in
    another encoding and with other line endings, each in place
    (:mod:`navigator.lib.file_ops.textconv`).

    **A departure**, asked for: DOS Navigator converted text only through the
    viewer's ``*.XLT`` tables, so there is no ``cm*`` to name it after.  Not
    bound: the key is the user's to give.
    """


class DirHistory(Command):
    """Alt+Backspace, Panel > History of directories: where the panels have been.

    DOS Navigator's ``cmDirHistory`` (``DirHistoryMenu``).
    """


class JumpToDirectory(Command):
    """Alt+J, Panel > Jump to directory: zoxide's directories and the panels'
    history, searched by fzf on the console; the active panel goes to the one
    chosen.  Not DOS Navigator's (a departure, asked for).
    """


class ListOfDirs(Command):
    """Alt+Shift+0, Panel > Quick dirs: the bookmarks box for the active panel.

    DOS Navigator's ``cmListOfDirs`` (``DoQuickChange``), which listed its
    quick directories; they are the bookmarks here.
    """


@dataclass(frozen=True, slots=True)
class QuickChange(Command):
    """Alt+1 .. Alt+9: the active panel to bookmark *slot*, no box.

    DOS Navigator's ``cmQuickChange1`` .. ``cmQuickChange9``.
    """

    slot: int = 1


@dataclass(frozen=True, slots=True)
class StoreQuickDir(Command):
    """Alt+Shift+1 .. Alt+Shift+9: the active panel's directory bookmarked at
    place *slot*, asked first (``dlPromptForQDir``)."""

    slot: int = 1


class AdvancedFilter(Command):
    """Alt+Del, Panel > Selection > Advanced filter: show or hide files by extension.

    DOS Navigator's ``cmAdvFilter`` (``CM_AdvancedFilter``).
    """


class SetupColumns(Command):
    """Alt+K, Panel > Setup columns: which columns the panel shows.

    DOS Navigator's ``cmSetupColumns`` (``CM_SetShowParms``).
    """


class DirBranch(Command):
    """Panel > Directory Branch: every file below the directory, in one listing.

    DOS Navigator's ``cmDirBranch`` (``CM_Branch``, ``OpenDirectory``).  Its
    Ctrl+H is Navigator's hidden-files key, so it has the menu alone.
    """


class ReadFileList(Command):
    """Alt+V, Panel > Read file list: the list file at the cursor as a listing.

    DOS Navigator's ``cmPanelMakeList`` (``TFindDrive.InitList``).
    """


class Panelize(Command):
    """Alt+O, Panel > Panelize command: what a command prints, as a listing.

    A departure: Midnight Commander's *External panelize*; DOS Navigator had
    no command of its own for it (:mod:`navigator.lib.file_ops.panelize`).
    """


class FindDuplicates(Command):
    """Panel > Find duplicates: identical files below the panel's directory, as a listing.

    A departure, asked for: DOS Navigator had no such command
    (:mod:`navigator.lib.file_ops.duplicates`).
    """


class MultiRename(Command):
    """Alt+A, File > Multi-rename: the tagged files renamed by a pattern.

    A departure: Total Commander's *Multi-Rename Tool* (its Ctrl+M is Enter
    in a terminal); DOS Navigator's group rename was F6's ``*``/``?`` mask
    (:mod:`navigator.lib.file_ops.multirename`).
    """


@dataclass(frozen=True, slots=True)
class Undo(Command):
    """Ctrl+Z, File > Undo: the session's newest move, rename, delete to the
    Trash or new directory taken back (:mod:`navigator.lib.file_ops.undo`).

    Not DOS Navigator's, which had no undo outside its editors.  *by_key* is
    Ctrl+Z, which steps aside while the command line has text.
    """

    by_key: bool = False


class RestoreTrash(Command):
    """File > Restore from Trash: what is selected in the Trash put back where it came from.

    Not DOS Navigator's: its undelete was the *Reanimator*
    (:mod:`navigator.lib.drives.trash`).
    """


class ChangeInactive(Command):
    """Shift+Enter in a *Find:* listing: the other panel goes to the file.

    DOS Navigator's ``cmChangeInactive``, ``cmFindGotoFile`` sent to the
    passive panel.
    """

    title = "Show in other panel"


class GoToFile(Command):
    """Enter in a *Find:* listing, as a command for the right-click menu: the
    found file's own directory, the cursor on it -- DN's ``GotoFile``.  Not
    bound: Enter is the panel's own (``Panel.choose``)."""

    title = "Go to file"


class CompareDir(Command):
    """Panel > Compare directories: tag what each panel has that the other
    lacks or has older.

    DOS Navigator's ``cmCompareDir``.  Its Ctrl+C is not bound: that key is
    kept for copying to the clipboard.
    """


class DiffFiles(Command):
    """File > Compare files: two files side by side, line against line.

    **A departure**: DOS Navigator compared files only to tell whether they
    were the same (``CompareFiles``, behind *Compare directories*), so the
    name is not its.  Not bound: the key is the user's to give.
    """

    title = "Compare"


@dataclass(frozen=True, slots=True)
class SetSyncAction(Command):
    """In the *Synchronize* window, what is done with the row under the
    cursor: ``right`` or ``left`` (copied that way), ``skip``, ``delete``, or
    ``default`` for what its status suggests.  Total Commander's keys, as the
    window is its."""

    action: str = "default"


@dataclass(frozen=True, slots=True)
class SetAllSyncActions(Command):
    """In the *Synchronize* window, every row that allows it copied one way:
    ``right`` or ``left``; ``default`` gives each its own back."""

    action: str = "default"


class Synchronize(Command):
    """F5 in the *Synchronize* window: do what its rows say."""

    title = "Sync"


@dataclass(frozen=True, slots=True)
class ToggleSyncShow(Command):
    """In the *Synchronize* window, one of the *Show* boxes ticked or cleared:
    ``group`` is its bit -- 0 on the left alone, 1 on the right alone, 2
    different, 3 identical (``dirsync.SHOW_GROUPS``).  What is not shown is
    not synchronized either."""

    group: int = 0


class SyncSetup(Command):
    """The *Synchronize* window's *Options*: the file mask, how near two
    times are the same, and *Asymmetric* -- then both trees compared again."""


class ToggleHidden(Command):
    """Ctrl+H: show or hide the active panel's dot-files.

    DOS Navigator's nearest is ``ossShowHidden``, a system option for every
    panel; this is per panel, as Ctrl+Y's show mode is, and the key is ours.
    It was DN's *Directory Branch*, which does not exist yet and so gave it
    up.  A legacy terminal sends Ctrl+H as the byte 0x08, which reaches this
    only where the tty says Backspace is 0x7F -- xfce4-terminal, GNOME
    Terminal, xterm -- and is Backspace anywhere else, where the menu is the
    way in.
    """

    title = "Hidden"


class ToggleInfoLines(Command):
    """Alt+I: show or hide the active panel's footer -- the *Info divider*
    and the *Totals* and *Free space* lines under the listing.

    Ours, per panel as Ctrl+H is: DN changed them only through the
    *Display* boxes of Panel Options and New Manager defaults.  The key was
    DN's second (uncaptioned) ``cmDiskInfo``, the information panel's, which
    Ctrl+L still is -- taken for this, a departure.  No title,
    so the Alt key bar keeps its room for the keys DN put there.
    """


class ArchiveFiles(Command):
    """Shift+F1, ``cmPanelArcFiles``: File > Archive > *Create archive...*, DN's
    *Copy to archive*."""

    title = "Arc"


class ExtractArchive(Command):
    """Shift+F2, ``cmExtractArchive``: the archives at the cursor or tagged,
    outside them, extracted -- the *Extract files* box asking where."""

    title = "Ext"


class ExtractTo(Command):
    """``cmExtractTo``: in an archive, what is tagged (or at the cursor)
    extracted through the *Extract files* box.

    DN put it on F4 in an archive panel's key bar (``hcArchives``); here F4
    stays Edit, which works in an archive, and this is Panel > *Extract
    to*: a recorded departure.
    """


class ArcTest(Command):
    """``cmArcTest``: in an archive, what is tagged (or the whole archive,
    at ``..``) read through and its checks made.

    DN's F6 in an archive panel; here Panel > *Test archive*, F6 staying
    Rename/Move -- the same departure as :class:`ExtractTo`.
    """


class OpenArchive(Command):
    """File > Archive > *Open archive*: the file at the cursor opened as an
    archive whatever its name -- an AppImage, which Enter runs, a static
    library's ``.a`` -- what Ctrl+PgDn (:class:`GoInto`) does on a file.
    Not DN's: its archives were known by signature, Enter trying every file."""


class MountImage(Command):
    """Disk > *Mount image*: the ``.iso``/``.img`` at the cursor mounted and
    opened, as Enter does (*ENTER mounts disc images* on or off).  Not DN's,
    which had no loop devices (:func:`navigator.lib.system.udisks.attach_image`)."""


class UnmountImage(Command):
    """The panel's right-click *Unmount image*: the disk image the panel is
    in (or at the cursor, mounted) unmounted and its loop device detached,
    the panels inside it first taken back to the image file.  Not DN's,
    which had no loop devices (:func:`navigator.lib.system.udisks.image_at`)."""


class EditNamed(Command):
    """Shift+F4, ``cmXEditFile``: edit a file whose name is asked for."""

    title = "Edit..."


@dataclass(frozen=True, slots=True)
class DeleteSingle(Command):
    """Shift+F8, ``cmSingleDel``: the file under the cursor, not the selection.

    Shift+Del too, the File menu's key for it.  *by_key* is that Shift+Del,
    which steps aside while the command line has text, where it cuts.
    """

    title = "Del"
    by_key: bool = False


@dataclass(frozen=True, slots=True)
class PutInClipboard(Command):
    """Ctrl+C, Ctrl+Ins: the selection's paths on the clipboard, and the
    entries kept to be copied by a paste (:mod:`navigator.lib.file_ops.clip`).

    Ctrl+Ins is DOS Navigator's own, ``_CtrlIns`` posting
    ``cmPutInClipboard``, which put the names there and kept nothing.
    *by_key*: with text on the command line it steps aside, and the key is
    the line's, as Del is.
    """

    by_key: bool = False


@dataclass(frozen=True, slots=True)
class CutToClipboard(Command):
    """Ctrl+X, Ctrl+Del: as :class:`PutInClipboard`, to be moved.  A departure:
    DN's panel Ctrl+Del took the entries off the listing, which was never
    ported.  With text on the line Ctrl+X walks the command history as before."""

    by_key: bool = False


@dataclass(frozen=True, slots=True)
class PasteFromClipboard(Command):
    """Ctrl+V, Shift+Ins: the clipped entries into the active panel's
    directory, through F5's or F6's dialog.  A departure, named after
    ``cmGetFromClipboard``.  Without a clip, or with text on the line, the key
    pastes text on the command line as before."""

    by_key: bool = False


@dataclass(frozen=True, slots=True)
class ClearClipboard(Command):
    """Esc while files wait to be pasted: forget them.  Otherwise Esc is what
    it was -- clearing the line, or *ESC for user screen*."""

    by_key: bool = False


__all__ = [
    "UserMenu",
    "View",
    "OpenWith",
    "ViewAsText",
    "ViewAsHex",
    "ViewAsDataBase",
    "ViewAsSpreadsheet",
    "Edit",
    "Copy",
    "RenameMove",
    "MakeLink",
    "EditLinkTarget",
    "LinkRelative",
    "LinkAbsolute",
    "SelectBrokenLinks",
    "SelectBadNames",
    "ShowHardLinks",
    "ChangeAttributes",
    "MakeDirectory",
    "Delete",
    "SwitchPanel",
    "Rescan",
    "ChangeDirectory",
    "ToggleTree",
    "SortBy",
    "CountLength",
    "UuEncode",
    "SplitCombine",
    "UuDecode",
    "CalculateChecksums",
    "VerifyChecksums",
    "EncryptFiles",
    "DecryptFiles",
    "ConvertText",
    "CompareDir",
    "DiffFiles",
    "SetSyncAction",
    "SetAllSyncActions",
    "Synchronize",
    "ToggleSyncShow",
    "SyncSetup",
    "ChangeInactive",
    "GoToFile",
    "ReadFileList",
    "Panelize",
    "MultiRename",
    "Undo",
    "RestoreTrash",
    "DirBranch",
    "FindDuplicates",
    "SetupColumns",
    "AdvancedFilter",
    "DirHistory",
    "JumpToDirectory",
    "ListOfDirs",
    "QuickChange",
    "StoreQuickDir",
    "SwapPanels",
    "ChangeDrive",
    "ChangeLeft",
    "ChangeRight",
    "PanelSetup",
    "RememberDirectory",
    "RememberedDirectories",
    "MakeList",
    "FastRename",
    "QuickRename",
    "FindFile",
    "ReplaceInFiles",
    "Calculator",
    "PrintFile",
    "DiskInfo",
    "GoToTreeDirectory",
    "QuickView",
    "ToggleMark",
    "GoParent",
    "GoRoot",
    "EnterWithoutArchive",
    "GoInto",
    "OpenArchive",
    "ScrollNames",
    "MoveSeparator",
    "SelectGroup",
    "SelectSimilar",
    "UnselectSimilar",
    "UnselectGroup",
    "InvertSelection",
    "SelectAll",
    "ToggleShowMode",
    "ToggleHidden",
    "ToggleInfoLines",
    "ArchiveFiles",
    "ExtractArchive",
    "EditNamed",
    "DeleteSingle",
    "PutInClipboard",
    "CutToClipboard",
    "PasteFromClipboard",
    "ClearClipboard",
]
