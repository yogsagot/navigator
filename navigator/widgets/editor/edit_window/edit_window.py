"""The handlers behind ``edit_window.nml``: saving, and closing with a question.

The keys that *edit* are ``FileEditor``'s own and reach it first along the
focus path; what is here is what concerns the file as a whole.

**Closing asks about a changed text**, as ``TFileEditor.Valid`` did on
``cmClose``: *File %s was modified. Save?* with Yes, No and Cancel -- the file
named by its path cut to 30 characters, ``Cut(EditName, 30)`` (:func:`cut_path`),
as the overwrite and read-only questions name it too.  The
question is asked from :meth:`ask_to_close`, which the window's close runs as a
task -- a handler that waited on the dialog would hold the loop the dialog's
keys arrive on -- so Esc, Alt+F3, the close icon, Window > Close all and
Alt+X all ask it the same way.
"""

from __future__ import annotations

import asyncio
import os
import stat
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any

from navkit.capabilities import GLYPHS_UNICODE
from navkit.events import DoubleClickEvent, Event
from navkit.i18n import tr, tr_n
from navkit.reactive import bind, effect, reactive
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollEvent
from navml.widgets.window import Window

from navigator.lib.editor import encodings
from navigator.lib.editor.document import Document, encode_lines, read_text
from navigator.lib.editor.lock import refuse_if_locked
from navigator.lib.editor.paragraph import fix_margins
from navigator.lib.editor.save import marked_read_only, write_file
from navigator.lib.config.file_history import place_window, window_values
from navigator.lib.cut import cut_path
from navigator.models.edit_record import EditRecord
from navigator.commands import NewView
from navigator.settings import SETTINGS
from navigator.widgets.editor.commands import (
    Replace,
    StartSearch,
    BlockRead,
    BlockWrite,
    PrintBlock,
    ChooseEncoding,
    ChooseLineEnding,
    CloseFindBar,
    SetFileType,
    ShowFindBar,
    SwitchPreview,
    ShowReplaceBar,
)
from navigator.widgets.editor.file_type_menu import choose_file_type, fill_file_types
from navigator.widgets.editor.format_menu import fill_encodings, fill_line_endings
from navigator.widgets.editor import panes
from navigator.widgets.editor.option_items import editor_items


def unencodable(lines: list[str], where: tuple[int, int], encoding: str) -> OSError:
    """Why a text cannot be written in *encoding*: the first character it has
    not, at *where* in *lines* -- as an ``OSError``, so it is said as a write
    that failed is, and nothing was written."""
    line, index = where
    char = lines[line][index] if index < len(lines[line]) else "?"
    message = tr("{char} (U+{code:04X}) on line {line} cannot be written in {encoding}").format(
        char=char, code=ord(char), line=line + 1, encoding=encodings.label(encoding))
    error = OSError(message)
    error.strerror = message
    return error


@dataclass(frozen=True, slots=True)
class FileSaved(Event):
    """A file was written: the panels showing its directory re-read it.

    DN's ``FileChanged``, which broadcast ``cmRereadDir`` for the directory.
    *land*: the re-read puts the cursor on it, as F7's on a directory --
    for a file the write made (Shift+F4's new file, saved the first time) or
    an operation's result (Checksums' lists).
    """

    path: Path
    land: bool = False


class EditWindow(Window):
    """A file in an editor window: F4, and File > Edit.

    Raises ``OSError`` from the constructor if *path* cannot be read, so the
    caller can say so before a window that shows nothing is opened.  With
    *new*, a file that does not exist yet is an empty text that saving creates.
    Given the *document*, already read from *path* on a thread
    (``navigator.widgets.editor.loading``), the window reads nothing itself.
    """

    emits = (FileSaved,)

    #: The bottom frame's two markers' boxes, a departure: no key by default,
    #: but listed so Key bindings can give them one.
    keyless_commands = (ChooseLineEnding(), ChooseEncoding())

    #: A copy from another drive written here whose upload failed or was
    #: declined: the text is saved, but not where it came from.  It counts as
    #: unsaved -- the title stays marked, and closing asks before the copy is
    #: deleted (:func:`~navigator.widgets.drives.use_file.offer_upload`).
    unsent: bool = reactive(False)

    #: Whether this window takes the rectangle a file's record keeps, and
    #: is where *Store editor position* opens the next editor: a window of
    #: one file does; a project's, which shows many, keeps its own.
    follows_file_place = True

    def __init__(
        self, path: Path | str | None, *, document: Document | None = None, new: bool = False,
        smartpad: bool = False, share: Any = None, **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        #: SmartPad's window (``navigator.lib.utilities.smartpad``): its own title, no edit
        #: history, and saved without a question on the way out.
        self.smartpad = smartpad
        #: The file's copy fetched from another drive, for an editor opened on
        #: one there (``UseFile``): F2 writes the copy and then puts it back,
        #: the title names where it came from, and closing deletes it.
        self.use_set: Any = None
        #: Called once the window has closed -- Services removes the
        #: ``<unit>.d`` directory it made for an override never saved.
        self.after_close: Any = None
        #: One save at a time: a second F2, or *Yes* to *Save?* while one is
        #: still writing, waits for it and then writes what the text is then.
        self._saving = asyncio.Lock()
        #: Whether the last :meth:`_write` made the file, rather than
        #: writing over one: what :class:`FileSaved` says as ``created``.
        self._created = False
        #: Where the pane's divider was taken hold of, while it is held.
        self._pane_grab: int | None = None
        #: The panes made for this window, by name: kept while it lives.
        self._panes: dict[str, Any] = {}
        if share is not None:
            # Window > *New view* (not DN's): *share*'s text, its undo history
            # and its save; the copy from another drive is the text's too.
            self.editor.share(share.editor)
            self.use_set = share.use_set
            self.unsent = share.unsent
        elif document is None:
            self.editor.open(path, new=new)
        else:
            self.editor.use_document(path, document)
        self.title = bind(lambda _o: self._title(), yielding=True)
        fill_file_types(self.edit_menu_file_type, self)
        fill_line_endings(self.edit_menu_line_endings)
        fill_encodings(self.edit_menu_encoding)
        self.options.items = editor_items(self.editor)

    def mounted(self) -> None:
        super().mounted()
        effect(self, EditWindow._follow_modified)
        effect(self, EditWindow._follow_bounds)

    def _follow_bounds(self) -> None:
        """``TEditWindow.ChangeBounds``: unless SmartPad or modal, this rectangle is
        where *Store editor position* opens the next new editor (``TempBounds``)."""
        from navigator.lib.config import file_history

        _ = (self.x, self.y, self.width, self.height, self.zoomed)
        if self.smartpad or self.parent is None or not self.follows_file_place:
            return
        file_history.remember_edit_bounds(self)

    def _follow_modified(self) -> None:
        """``.modified`` while the text is changed, which ``EditWindow.modified::title`` turns yellow.

        A departure, asked for: DN marked a changed text on the info line alone.
        """
        if self.unsaved():
            self.add_class("modified")
        else:
            self.remove_class("modified")

    def _title(self) -> str:
        """``dlEditTitle`` -- ``Edit - `` and the whole name -- or SmartPad's own.

        A changed text puts the info line's mark in front (a departure, asked
        for, with the yellow title: DN's title never changed).
        """
        if self.smartpad:
            title = tr("SmartPad(TM) - {path}").format(path=self.editor.path)
        elif self.use_set is not None:
            title = tr("Edit - {path}").format(path=self.use_set.copies[0].origin)
        else:
            title = tr("Edit - {path}").format(path=self.editor.path)
        if self.unsaved():
            title = ("☼ " if self.editor.glyphs >= GLYPHS_UNICODE else "* ") + title
        self.editor.revision
        views = self.editor.buffer.views
        if len(views) > 1 and self.editor in views:
            # Window > *New view*: which of the text's windows this is.
            title += f" :{views.index(self.editor) + 1}"
        return title

    def list_name(self) -> str:
        """Window > List's line: the title, which already says ``Edit - ``."""
        return self._title()

    def short_name(self) -> str:
        """The window strip's: the file's name alone, marked while changed."""
        path = self.use_set.copies[0].origin if self.use_set is not None else self.editor.path
        name = PurePosixPath(str(path)).name if path is not None else ""
        if self.unsaved():
            name = ("☼ " if self.editor.glyphs >= GLYPHS_UNICODE else "* ") + name
        return name

    # -- the File Edit History -------------------------------------------------

    def remember_history(self) -> None:
        """``StoreEditInfo``: this file's record, as the editor is now -- never
        SmartPad's (``not SmartPad and ... StoreEditInfo``)."""
        editor = self.editor
        if self.smartpad or not SETTINGS.interface.track_editing or editor.path is None:
            return
        if self.use_set is not None:
            return  # a temporary copy: no place to come back to
        EditRecord.store(
            editor.path,
            **window_values(self),
            line=editor.line,
            col=editor.col,
            top=editor.top,
            left=editor.left,
            overwrite=editor.overwrite,
            vertical_blocks=editor.vertical_blocks,
            highlight=editor.syntax_highlight,
            file_type=editor.file_type,
            marks=editor.markers_text(),
            block=editor.block_place(),
            block_hidden=editor.block_hidden,
            highlight_line=editor.highlight_line,
            highlight_column=editor.highlight_column,
            auto_indent=editor.auto_indent,
            justify_on_wrap=editor.justify_on_wrap,
            auto_brackets=editor.auto_brackets,
            insert_tabs=editor.insert_tabs,
            line_numbers=editor.line_numbers,
            soft_wrap=editor.soft_wrap,
            pane=self.pane or "",
            pane_width=int(self.pane_width),
            left_margin=editor.margins[0],
            right_margin=editor.margins[1],
            paragraph=editor.margins[2],
        )

    def recall_history(self) -> None:
        """``EditFile``: put the window and the editor back as the record says.

        Called once the window is on its desktop.  A file with no record gets
        one now.  The rectangle, scroll and cursor come back with the rest
        whenever *Track editing* is on, as ``EditFile`` put them back
        (``DNUTIL.PAS:1337``); *Store editor position* is where a *new* editor
        opens (``file_history.place_last_edit``).  A cursor past the end of a text that has
        since got shorter lands on its last line, which ``ScrollTo`` and
        ``Pos`` clamped too.
        """
        editor = self.editor
        if not SETTINGS.interface.track_editing or editor.path is None:
            return
        record = EditRecord.find(editor.path)
        if record is None:
            self.remember_history()
            return
        editor.overwrite = record.overwrite
        editor.vertical_blocks = record.vertical_blocks
        editor.syntax_highlight = record.highlight
        editor.file_type = record.file_type
        # The markers are the text's, not the window's place: back whatever
        # *Store editor position* says, as ``fMarks`` came back.
        editor.restore_markers(record.marks)
        # The modes come back with them, as ``EditFile`` put every one back.
        # None is a record from before they were kept: the setup's value stays.
        for name in ("highlight_line", "highlight_column", "auto_indent",
                     "justify_on_wrap", "auto_brackets", "insert_tabs",
                     "line_numbers", "soft_wrap"):
            value = getattr(record, name)
            if value is not None:
                setattr(editor, name, value)
        # Column blocks win over soft wrap, as Editor > Options keeps them apart.
        editor.settle_modes()
        margins = (record.left_margin, record.right_margin, record.paragraph)
        if None not in margins:
            editor.margins = fix_margins(*margins)
        editor.restore_block_place(record.block, record.block_hidden)
        # A record from before panes has the split preview's switch instead.
        width = record.pane_width if record.pane_width is not None else record.preview_width
        if width is not None:
            self.pane_width = max(0, width)
        self.restore_pane(record.pane if record.pane is not None else ("preview" if record.preview else ""))
        if self.follows_file_place:
            place_window(self, record)
        self._put_place(record.line, record.col, record.top, record.left)

    def _put_place(self, line: int, col: int, top: int, left: int) -> None:
        """The scroll and cursor put back, a line past a shorter text's end on
        its last, as ``ScrollTo`` and ``Pos`` clamped them.

        The cursor first, then the view: the cursor's move scrolls to it, and
        a view left scrolled away from the cursor -- the wheel moves no cursor
        -- came back at the cursor instead of as it was left."""
        editor = self.editor
        last = max(0, editor.line_count - 1)
        editor._move_to(line, col)
        editor.top = min(max(0, top), last)
        editor.left = max(0, left)

    #: What a saved desktop keeps of an editor beside its place, markers and
    #: margins: ``TFileEditor.Store``'s modes, then Navigator's own switches.
    #: Insert mode is not, ``LoadFile`` setting it again; nor the block.
    DESKTOP_MODES = (
        "syntax_highlight", "highlight_line", "highlight_column", "auto_indent", "vertical_blocks",
        "back_indent", "justify_on_wrap", "optimal_fill", "autowrap", "auto_brackets",
        "insert_tabs", "line_numbers", "soft_wrap",
    )

    def desktop_state(self) -> dict[str, Any]:
        """``TFileEditor.Store`` (``MICROED.PAS:540``): what a saved desktop keeps of
        this editor, whatever *Track editing* says."""
        editor = self.editor
        state: dict[str, Any] = {
            "line": editor.line, "col": editor.col, "top": editor.top, "left": editor.left,
            "marks": editor.markers_text(), "margins": list(editor.margins),
            "file_type": editor.file_type,
        }
        state.update({name: bool(getattr(editor, name)) for name in self.DESKTOP_MODES})
        state.update(pane=self.pane or "", pane_width=int(self.pane_width))
        return state

    def restore_desktop_state(self, state: dict[str, Any]) -> None:
        """``TFileEditor.Awaken``: *state* back, after the file's own record --
        each key that is there and of the right type, the rest left as they are."""
        editor = self.editor
        for name in self.DESKTOP_MODES:
            if isinstance(state.get(name), bool):
                setattr(editor, name, state[name])
        if isinstance(state.get("file_type"), str):
            editor.file_type = state["file_type"]
        editor.settle_modes()
        margins = state.get("margins")
        if isinstance(margins, list) and len(margins) == 3 and all(isinstance(m, int) for m in margins):
            editor.margins = fix_margins(*margins)
        if isinstance(state.get("marks"), str):
            editor.restore_markers(state["marks"])
        # A desktop saved before panes has the split preview's switch instead.
        width = state.get("pane_width", state.get("preview_width"))
        if isinstance(width, int):
            self.pane_width = max(0, width)
        if isinstance(state.get("pane"), str):
            self.restore_pane(state["pane"])
        elif isinstance(state.get("preview"), bool):
            self.restore_pane("preview" if state["preview"] else "")
        place = [state.get(key) for key in ("line", "col", "top", "left")]
        if all(isinstance(value, int) for value in place):
            self._put_place(*place)

    def close(self) -> None:
        # ``TFileEditor.Valid(cmClose)``: the record is written once closing
        # has been agreed to, which is when this is called.
        others = self.views_of_text()
        if others:
            # Window > *New view*: the text stays in its other windows, and the
            # last of them to close is the one that records, asks and cleans up.
            self.editor.unlock_file()
            self.editor._leave_buffer()
            for view in others:
                view.editor.revision += 1
            if self.after_close is not None and others[0].after_close is None:
                others[0].after_close, self.after_close = self.after_close, None
            super().close()
            return
        if self.parent is not None:
            self.remember_history()
        self.editor.unlock_file()
        self.editor._leave_buffer()
        app = self.application
        super().close()
        if self.use_set is not None:
            from navigator.widgets.drives.use_file import let_go

            # An F2's upload still going is waited out first.
            use, self.use_set = self.use_set, None
            let_go(app, use)
        after, self.after_close = self.after_close, None
        if after is not None:
            after()

    # -- saving ------------------------------------------------------------------

    async def _confirm_save(self) -> None:
        """*Confirm file save* first, under Confirmations' *Editor file save*.

        A departure, asked for: DN's F2 wrote at once.  Only F2 (and Ctrl+S)
        asks -- Save all, and the Yes of closing's *Save?*, have been asked
        already.
        """
        if SETTINGS.confirmations.save:
            path = self.editor.path
            answer = await Dialog(
                title=tr("Confirm file save"),
                prompt=tr("Save file {name}?").format(name=path.name if path is not None else ""),
                buttons="yes-no",
            ).execute(self.application)
            if answer is not True:
                return
        await self.save()

    async def save(self) -> bool:
        """Write the file; say why not if it cannot be.  True when written.

        ``SaveFile``: a file marked read-only asks ``dlED_ModifyRO`` first
        (:meth:`_modify_read_only`), and Cancel leaves the text unsaved -- a
        close that asked *Save?* stays open.  Its mode is put back after.  A
        write refused permission offers *As root* (:meth:`_write_or_root`).
        """
        path = self.editor.path
        if path is None:
            await self._say(tr("Cannot write {path}: {error}").format(path=path, error="no file name"))
            return False
        restore: int | None = None
        if self.use_set is None:
            # A copy fetched from another drive: its mode is not the original's.
            answer = await self._modify_read_only(path)
            if answer is False:
                return False
            restore = answer
        try:
            written = await self._write_or_root(path, backup=SETTINGS.editor.create_backup)
        finally:
            if restore is not None:
                try:
                    path.chmod(stat.S_IMODE(restore))
                except OSError:
                    pass
        if written is None:
            return False
        if written and self.use_set is not None:
            # From another drive: the copy is written, and goes back now --
            # an F2 is the asking.
            # Only once it is there is it saved: a failed or declined upload
            # leaves the window unsaved, its copy kept for another F2.
            from navigator.widgets.drives.use_file import put_back

            sent = await put_back(self.application, self.use_set, ask=False)
            for window in (self, *self.views_of_text()):
                window.unsent = not sent
            return sent
        if written and not self.smartpad and self.parent is not None:
            # ``FileChanged``, which SmartPad's own file never set off.
            await self.emit(FileSaved(path, land=self._created))
        return written

    async def _write_or_root(self, path: Path, backup: bool = False) -> bool | None:
        """:meth:`_write`, saying why not if it cannot be: True written, False
        cancelled, None failed (and said).

        A write refused permission offers *As root* (a departure;
        :mod:`navigator.lib.system.elevate`) and is tried again through the
        root helper, as the editor writes a file there.
        """
        from navigator.lib.plugins.hooks import ask_write, refusal_text, told_written
        from navigator.lib.system.elevate import ELEVATION, refused

        # A plugin's say (``file.write``): a refusal is said as a failure is.
        asked = await ask_write(path, "editor")
        if asked.vetoed:
            await self._say(refusal_text(asked))
            return None
        as_root = False
        while True:
            try:
                written = await self._write(path, backup=backup, as_root=as_root)
                if written:
                    told_written(path, "editor", asked.get("exists"))
                return written
            except OSError as error:
                message = tr("Cannot write {path}: {error}").format(path=path, error=error.strerror or error)
                if (not as_root and refused(error) and self.use_set is None
                        and await asyncio.to_thread(ELEVATION.available)):
                    from navigator.widgets.file_ops.as_root import ask_as_root

                    if await ask_as_root(self.application, message):
                        as_root = True
                        continue
                    return None
                await self._say(message)
                return None

    async def _write(self, path: Path, backup: bool = False, as_root: bool = False) -> bool:
        """The text to *path*, on a thread: DN's ``SaveFile`` behind ``WriteMsg``.

        The text is taken as it is when the write starts; what is typed while
        it runs is not in the file, and leaves the text changed.  *Writing
        file* comes up if it takes a while, and *Cancel* there leaves the file
        as it was.  True once written, False if cancelled; raises ``OSError``.
        *backup* keeps the old file as ``NAME.bak``: only F2 asks for one, as
        only ``SaveFile`` made one (``CheckForOver``'s, behind Save as and
        ^K W, ran when the file did not exist, and so never had one to make).
        *as_root* writes it through the root helper, which is let go of after.
        """
        from navigator.widgets.editor.loading import write_in_background

        async with self._saving:
            lines, endings, point = self.editor.snapshot()
            encoding = self.editor.document.encoding
            if encoding != encodings.UTF8:
                # Before anything is written: a character the encoding has
                # not would stop the write half way.
                where = await asyncio.to_thread(encodings.first_unencodable, lines, encoding)
                if where is not None:
                    raise unencodable(lines, where, encoding)

            self._created = False

            def write(job: Any) -> None:
                # On the thread, before the write: whether it makes the file.
                self._created = not os.path.lexists(path)
                if not as_root:
                    write_file(path, encode_lines(lines, endings, job, encoding=encoding), job, backup)
                    return
                from navigator.lib.drives.root import ROOT_DRIVE
                from navigator.lib.system.elevate import ELEVATION

                try:
                    ROOT_DRIVE.write_file(path, encode_lines(lines, endings, job, encoding=encoding), job, backup)
                finally:
                    ELEVATION.release()

            try:
                written = await write_in_background(self.application, write, total=len(lines))
            finally:
                # ``LockFile`` again, written or not: a save renames a new
                # file over the one locked, and the lock goes with that.
                self.editor.lock_file()
            if written:
                self.editor.saved(point)
            return written

    # -- the file type --------------------------------------------------------------

    async def on_set_file_type(self, event: SetFileType) -> bool:
        """Editor > *File type*."""
        self.set_file_type(event.file_type)
        return True

    # -- line endings and encoding (a departure, asked for: ``format_menu``) ----

    async def _choose_format(self, choose: Any, zone: tuple[int, int]) -> None:
        """The box over the marker clicked -- centred on the window while the
        markers are not shown -- and the command chosen given to the editor."""
        marks = self.marks
        at = None
        if marks.visible and marks.width:
            ox, oy = marks.offset()
            at = (ox + marks.x + zone[0], oy + marks.y)
        command = await choose(self, at)
        if command is not None:
            await self.editor.emit(command)

    async def _choose_file_type(self) -> None:
        file_type = await choose_file_type(self)
        if file_type is not None:
            self.set_file_type(file_type)

    def set_file_type(self, file_type: str) -> None:
        """The text coloured as *file_type*, highlighting switched on for a
        language, and the choice kept in the edit history straight away."""
        editor = self.editor
        editor.file_type = file_type
        if file_type:
            editor.syntax_highlight = True
        self.remember_history()

    def checks(self, command: Any) -> bool | None:
        if isinstance(command, SetFileType):
            return self.editor.file_type == command.file_type
        return super().checks(command)

    # -- ^K R and ^K W -------------------------------------------------------------

    def refusal(self, command: Any) -> str:
        if isinstance(command, (BlockWrite, PrintBlock)):
            return "" if self.editor.has_block else tr("No block is marked")
        if isinstance(command, NewView) and self.smartpad:
            return tr("Not for SmartPad")
        if isinstance(command, SwitchPreview) and self.pane != "preview":
            return self.pane_refusal("preview")
        return super().refusal(command)

    # -- the pane beside the text (not DN's) ---------------------------------------------

    #: The narrowest the text and the pane may be made by their divider.
    MIN_PANE = 12

    def pane_refusal(self, name: str) -> str:
        """Why pane *name* cannot be shown beside this text now, or "" when it
        can (``navigator.widgets.editor.panes``).  A window with no text (a
        project's with no tab open) shows none whatever this says."""
        return panes.refusal(name, self.editor)

    def can_show_pane(self, name: str) -> bool:
        """Whether pane *name* can be shown beside this text now."""
        return not self.pane_refusal(name)

    def toggle_pane(self, name: str) -> None:
        """Pane *name* shown beside the text in place of any other, or put away when it is the one shown."""
        if self.pane == name:
            self.pane = ""
        elif self.can_show_pane(name):
            self.show_pane(name)

    def show_pane(self, name: str) -> None:
        """Pane *name* -- or the one that replaces that name -- shown, made the
        first time; "" or a pane that is not there puts any away."""
        pane = panes.pane_named(name)
        if pane is None:
            self.pane = ""
            return
        self.pane_widget(pane.name)
        self.pane = pane.name

    def restore_pane(self, name: str) -> None:
        """A kept pane back -- when it can still be shown beside this text."""
        pane = panes.pane_named(name)
        self.show_pane(pane.name if pane is not None and self.can_show_pane(pane.name) else "")

    def pane_widget(self, name: str) -> Any:
        """Pane *name*'s widget in this window, made and put right of the
        divider the first time; None for a pane not registered."""
        found = self._panes.get(name)
        if found is not None:
            return found
        pane = panes.pane_named(name)
        if pane is None:
            return None
        widget = pane.make(self)
        widget.visible = bind(lambda _o, n=pane.name: self.pane == n and self.shows_text)
        widget.x = bind(lambda _o: max(0, self.width - 1 - self.pane_columns()))
        widget.width = bind(lambda _o: self.pane_columns())
        widget.y = bind(lambda _o: self.area_top)
        widget.height = bind(lambda _o: max(0, self.height - 1 - self.area_top))
        self.add(widget)
        # Under the find bar, which may stand over the edit area's corner.
        self.children.remove(widget)
        self.children.insert(self.children.index(self.find_bar), widget)
        self._panes[pane.name] = widget
        return widget

    def pane_columns(self) -> int:
        """The pane's width: none while none is shown, else :attr:`pane_width`
        -- half the area while that is 0 -- kept so the text and the pane
        each have :data:`MIN_PANE` columns, when there is room for both."""
        if not (self.pane and self.shows_text):
            return 0
        room = self.width - 1 - self.area_left - 1
        if room < 2 * self.MIN_PANE:
            return max(0, room // 2)
        wanted = self.pane_width or room // 2
        return max(self.MIN_PANE, min(room - self.MIN_PANE, wanted))

    def pane_room(self) -> int:
        """The columns the pane and its divider take from the text."""
        columns = self.pane_columns()
        return columns + 1 if columns else 0

    def pane_column(self) -> int:
        """The divider's column, in the window: just left of the pane."""
        return self.width - 2 - self.pane_columns()

    def pane_hit(self, x: int, y: int) -> bool:
        """Whether window cell (*x*, *y*) is on the pane's divider."""
        return bool(self.pane_columns()) and x == self.pane_column() and self.area_top <= y < self.height - 1

    def tooltip_at(self, x: int, y: int) -> str:
        if self.pane_hit(x, y):
            return "\n".join((tr("Drag to resize the preview"), tr("Double-click to split them evenly")))
        return super().tooltip_at(x, y)

    async def dispatch_mouse(self, event: Any) -> bool:
        """The pane's divider before the text or the pane under it."""
        local = event.translated(-self.x, -self.y)
        if (
            event.action == "press" and event.button == "left"
            and not isinstance(event, DoubleClickEvent)
            and self.pane_hit(local.x, local.y)
        ):
            desktop = getattr(self, "desktop", None) or self.parent
            if desktop is not None and not self.active and hasattr(desktop, "activate"):
                desktop.activate(self)
            self._pane_grab = local.x - self.pane_column()
            app = self.application
            if app is not None:
                app.capture_mouse(self)
            self.invalidate()
            return True
        return await super().dispatch_mouse(event)

    async def on_mouse_click(self, event: Any) -> bool:
        if self._pane_grab is None:
            return await super().on_mouse_click(event)
        if event.action == "release":
            self._pane_grab = None
            self.invalidate()
        elif event.action == "move":
            # The divider at the pointer: the pane is what is right of it.
            self.pane_width = max(1, self.width - 2 - (event.x - self._pane_grab))
        return True

    async def on_double_click(self, event: Any) -> bool:
        if self._pane_grab is None:
            return await super().on_double_click(event)
        self._pane_grab = None
        app = self.application
        if app is not None and app.mouse_capture is self:
            app.release_mouse()
        self.pane_width = 0
        self.invalidate()
        return True

    def render_after(self, surface: Any) -> None:
        """The pane's divider: a single line from the edit area's top to
        the bottom frame, joining the frame -- and a line above it, a project
        window's rule under its tabs, where they meet.  After the frame's
        own, which would paint over the joins."""
        super().render_after(surface)
        if self.pane_columns():
            column = self.pane_column()
            _, style = surface.get(column, 0)
            unicode = self.editor.glyphs >= GLYPHS_UNICODE
            for row in range(self.area_top, self.height - 1):
                surface.set_cell(column, row, "│" if unicode else "|", style)
            joins = {"═": "╤", "─": "┬"} if unicode else {}
            above, _ = surface.get(column, self.area_top - 1)
            if above in joins:
                surface.set_cell(column, self.area_top - 1, joins[above], style)
            feet = {"═": "╧", "─": "┴"} if unicode else {}
            below, _ = surface.get(column, self.height - 1)
            if below in feet:
                surface.set_cell(column, self.height - 1, feet[below], style)

    # -- Window > New view (not DN's) ---------------------------------------------------

    async def on_new_view(self, event: NewView) -> bool:
        """Another window on this text: one undo history and one save, its own
        cursor, scroll and block, opened a step down and right of this one."""
        if self.smartpad or self.parent is None:
            return True
        self.open_view()
        return True

    def open_view(self) -> EditWindow:
        """The new view itself, on this window's desktop, in front."""
        desktop = self.parent
        window = EditWindow(self.editor.path, share=self)
        desktop.open(window)
        if self.zoomed:
            if not window.zoomed:
                window.toggle_zoom()
        else:
            if window.zoomed:
                window.toggle_zoom()
            x = min(self.x + 1, max(0, desktop.width - self.width))
            y = min(self.y + 1, max(0, desktop.height - self.height))
            window.locate(x, y, self.width, self.height)
            window.layout(desktop.width, desktop.height)
        window.editor.focus()
        return window

    async def _ask_file(
        self, title: str, label: str, history_id: str, ok_text: str | None = None,
    ) -> Path | None:
        """``GetFileNameDialog``: DN's file dialog, with OK (or *ok_text*) and Help.

        It lists the active panel's directory first, which was DN's current
        one (:meth:`_start_directory`).
        """
        from navml.widgets.dialog.file_dialog import FileDialog

        directory = self._start_directory()
        dialog = FileDialog(
            title=title, label=label, history_id=history_id, ok_text=ok_text,
            directory=directory, hidden=SETTINGS.system.show_hidden,
        )
        name = await dialog.execute(self.application)
        return Path(name) if name else None

    def _start_directory(self) -> Path | None:
        """Where the file box opens: the active panel's directory, which was
        DN's current one -- the box browses the disk alone, so a panel off it
        (another drive, an archive) gives way to the other panel's, then the
        edited file's (not a copy fetched from elsewhere, whose directory is a
        private one), then home.  A ``root:`` panel's is its own directory."""
        from navigator.lib.drives.root import on_disk

        shell = getattr(self.application, "shell", None)
        manager = getattr(shell, "active_manager", None)
        if manager is not None:
            for panel in (manager.active_panel, manager.passive_panel):
                place = on_disk(panel.location) if panel is not None else None
                if place is not None and place.is_local:
                    return place.local
        if self.editor.path is not None and self.use_set is None:
            return self.editor.path.parent
        return Path.home() if manager is not None else None

    async def _block_file(self, title: str, label: str) -> Path | None:
        """^K R and ^K W's name, in the history they shared, ``hsEditPasteFrom``."""
        return await self._ask_file(title, label, "edit_paste_from")

    async def _check_for_over(self, path: Path, *, append: bool) -> tuple[bool, int | None] | None:
        """``CheckForOver``: whether *path* may be written, and how.

        Nothing to ask for a file that is not there.  One that is, is *OK to
        overwrite it?* -- with *Append* beside Yes where *append* allows it --
        and a read-only one *Modify it anyway?* as well
        (:meth:`_modify_read_only`, F2's too), its mode lifted for the write
        and handed back to be put back after.  Answers ``(append, mode)``, or
        None for Cancel.
        """
        if not path.exists():
            return False, None
        query = Dialog(
            title=tr("Warning"),
            prompt=tr("File {name}\nalready exists.\nOK to overwrite it?").format(name=cut_path(str(path))),
            buttons="yes-no-cancel" if append else "yes-no",
        )
        if append:
            query.no.text = tr("A~p~pend")
        else:
            query.no.text = tr("Cancel")
        answer = await query.execute(self.application)
        if answer is None or (answer is False and not append):
            return None
        appending = answer is False
        restore = await self._modify_read_only(path)
        if restore is False:
            return None
        return appending, restore

    async def _modify_read_only(self, path: Path) -> int | None | bool:
        """``dlED_ModifyRO`` (``mfConfirmation``): a file marked read-only
        (:func:`~navigator.lib.editor.save.marked_read_only`) asks *Modify it
        anyway?*, and OK lifts its owner's write bit, as ``SaveFile`` lifted
        the attribute.  Answers the mode to put back after the write, None
        for nothing to put back (not marked, or left to *As root*), or False
        for Cancel or a mode that could not be lifted (said)."""
        if not await asyncio.to_thread(marked_read_only, path):
            return None
        modify = await Dialog(
            title=tr("Confirm"),
            prompt=tr("File {name}\nis marked as Read-Only.\nModify it anyway?").format(name=cut_path(str(path))),
            buttons="ok-cancel",
        ).execute(self.application)
        if modify is not True:
            return False
        try:
            mode = path.stat().st_mode
            path.chmod(mode | stat.S_IWUSR)
        except OSError as error:
            from navigator.lib.system.elevate import ELEVATION, refused

            # Somebody else's file: the write is refused in its turn and
            # offers *As root*, which needs no mode lifted.
            if refused(error) and await asyncio.to_thread(ELEVATION.available):
                return None
            await self._say(tr("Cannot write {path}: {error}").format(path=path, error=error.strerror or error))
            return False
        return mode

    async def _say(self, message: str) -> None:
        await Dialog(title=tr("Error"), prompt=message, buttons="ok").execute(self.application)

    async def write_block(self) -> None:
        """^K W, ``BlockWrite``: the block to a file.

        An existing file is ``CheckForOver``'s question -- *Yes* replaces it,
        *Append* adds to its end, *Cancel* writes nothing -- and a read-only
        one is asked about again before it is changed.  The directory written
        to is re-read in every panel showing it (``cmRereadDir``).
        """
        text = self.editor.block_file_text()
        encoding = self.editor.document.encoding
        path = await self._block_file(tr("Copy block to"), tr("File ~N~ame"))
        if path is None:
            return
        answer = await self._check_for_over(path, append=True)
        if answer is None:
            return
        from navigator.lib.plugins.hooks import ask_write, refusal_text, told_written

        asked = await ask_write(path, "editor block")
        if asked.vetoed:
            await self._say(refusal_text(asked))
            return
        append, restore = answer
        # In the text's own encoding; a new file starts with its mark.
        try:
            data = (b"" if append else encodings.bom(encoding)) + encodings.encode(text, encoding)
        except UnicodeEncodeError:
            lines = text.split("\n")
            where = encodings.first_unencodable(lines, encoding) or (0, 0)
            await self._say(tr("Cannot write {path}: {error}").format(
                path=path, error=unencodable(lines, where, encoding).strerror))
            return
        from navigator.lib.system.elevate import ELEVATION, refused

        as_root = False

        def write(job: Any) -> None:
            if as_root:
                from navigator.lib.drives.location import Location
                from navigator.lib.drives.root import ROOT_DRIVE

                try:
                    if append:
                        job.cancellable = False
                        refuse_if_locked(path)
                        with ROOT_DRIVE.open_write(Location.of(path), append=True) as file:
                            file.write(data)
                    else:
                        ROOT_DRIVE.write_file(path, [data], job)
                finally:
                    ELEVATION.release()
            elif append:
                job.cancellable = False  # one write: all of it, or none
                refuse_if_locked(path)
                with open(path, "ab") as file:
                    file.write(data)
            else:
                write_file(path, data, job)

        from navigator.widgets.editor.loading import write_in_background

        try:
            while True:
                try:
                    written = await write_in_background(self.application, write)
                    break
                except OSError as error:
                    message = tr("Cannot write {path}: {error}").format(path=path, error=error.strerror or error)
                    # Refused permission: *As root* (a departure;
                    # :mod:`navigator.lib.system.elevate`).
                    if not as_root and refused(error) and await asyncio.to_thread(ELEVATION.available):
                        from navigator.widgets.file_ops.as_root import ask_as_root

                        if await ask_as_root(self.application, message):
                            as_root = True
                            continue
                        return
                    await self._say(message)
                    return
        finally:
            if restore is not None:
                try:
                    path.chmod(stat.S_IMODE(restore))
                except OSError:
                    pass
        if not written:
            return
        told_written(path, "editor block", asked.get("exists"))
        await self.emit(FileSaved(path))

    async def read_block(self) -> None:
        """^K R, ``BlockRead``: a file's text at the cursor, which the editor marks."""
        path = await self._block_file(tr("Paste from File"), tr("~P~aste from"))
        if path is None:
            return
        from navigator.lib.system.elevate import ELEVATION, refused
        from navigator.widgets.editor.loading import read_in_background

        as_root = False

        def read(job: Any, budget: Any) -> str:
            try:
                return read_text(path, job, budget=budget, as_root=as_root,
                                 fallback=SETTINGS.editor.fallback_encoding)
            finally:
                if as_root:
                    ELEVATION.release()

        while True:
            try:
                text = await read_in_background(self.application, read)
                break
            except OSError as error:
                message = tr("Cannot read {path}: {error}").format(path=path, error=error.strerror or error)
                # Refused permission: *As root* (a departure;
                # :mod:`navigator.lib.system.elevate`).
                if not as_root and refused(error) and await asyncio.to_thread(ELEVATION.available):
                    from navigator.widgets.file_ops.as_root import ask_as_root

                    if await ask_as_root(self.application, message):
                        as_root = True
                        continue
                    return
                await self._say(message)
                return
        if text is None:
            return
        self.editor.read_block(text)

    # -- Ctrl+F and Ctrl+R: the Find bar ---------------------------------------------------

    def enables(self, command: Any) -> bool:
        # Esc in the editor closes the bar while it shows, and the window else.
        if isinstance(command, CloseFindBar):
            return self.find_bar.visible
        if isinstance(command, (ShowFindBar, ShowReplaceBar)) and not self.find_bar.width:
            return False
        return super().enables(command)

    # -- F7: find and replace ------------------------------------------------------------

    #: ``ReplaceAll``: whether the last Replace was *Change all*, which Shift+F7 keeps.
    _replace_all = False

    async def start_search(self, *, replace: bool) -> None:
        """``StartSearch``: *Find* or *Replace*, then the search from where *Origin* says.

        *Entire scope* starts from the text's start, or its end searching
        backward, and the cursor goes back where it was if nothing is found.

        A departure, asked for: a block marked within one line is the text to
        find, where DN always took the word at the cursor.  A block over
        several lines cannot be found line by line, so it leaves the word.
        """
        from navigator.lib.editor import search
        from navigator.lib.editor.document import Pos
        from navigator.widgets.editor.find_dialog import FindDialog

        editor = self.editor
        word = editor.block_text if editor.has_block else ""
        if not word or "\n" in word:
            word = editor.word_at_cursor()
        answer = await FindDialog(word=word, replace=replace).execute(self.application)
        if answer is None:
            return
        self._replace_all = replace and answer == "all"
        at = None
        if not search.SEARCH.from_cursor:
            at = editor.document.end if search.SEARCH.backward else Pos(0, 0)
        await self.search(at=at)

    async def search(self, *, reverse: bool = False, at: Any = None) -> bool:
        """``TFileEditor.Search``: from *at* (else the cursor), with :data:`SEARCH`.

        A plain search stops at the first match.  A replacement asks each time
        while *Prompt on replace* is ticked -- *All* stops the asking -- and
        goes on only for *Change all*.  Nothing found says so.  *N replaces
        made* comes only when the loop runs out of matches -- *Change all*, or
        after *All* -- and counts the matches found without asking, as DN's
        ``Inc(NumRep)`` did: not the one *All* was pressed on.  One replacement,
        or Cancel, says nothing (DN's ``goto LExit``).  True when something was found.
        """
        from navigator.lib.editor import search
        from navigator.widgets.editor.replace_query import ReplaceQuery

        data, editor = search.SEARCH, self.editor
        backward = data.backward != reverse
        if not data.text or (data.selected and not editor.has_block):
            return False
        here = editor._mark_pos()
        if at is None:
            at = here
            # ``if SearchOnDisplay then Search``: with the last match still lit,
            # a search the other way starts from its far side, not into it.
            shown = editor.found_on_display()
            if shown is not None:
                at = shown[0] if backward else shown[1]
        replace_all, prompt = self._replace_all, data.prompt
        found_any, made, ran_out = False, 0, False
        while True:
            found = editor.find(at, data, backward=backward)
            if found is None:
                ran_out = True
                break
            found_any = True
            editor.show_found(found, backward=backward)
            if data.new is None:
                return True
            choice = "yes"
            unasked = not prompt
            if prompt:
                choice = await ReplaceQuery().execute(self.application)
                if choice == "all":
                    choice, replace_all, prompt = "yes", True, False
            if choice is None:
                return True
            if choice == "yes":
                end = editor.replace_found(found, editor.replacement(found, data))
                at = found[0] if backward else end
                editor._go(at)
                if unasked:
                    made += 1
            else:
                at = found[0] if backward else found[1]
            if not replace_all:
                break
        if not found_any:
            editor._go_column(here.line, editor._column(here))
            await Dialog(title=tr("Error"), prompt=tr("Search string not found"), buttons="ok").execute(
                self.application,
            )
            return False
        if ran_out and made:
            await Dialog(
                title=tr("Information"), prompt=tr_n("{n} replace made", "{n} replaces made", made), buttons="ok",
            ).execute(self.application)
        return True

    # -- Paragraph > Margins -------------------------------------------------------------

    async def set_margins(self) -> None:
        """``SetFormat``: *Format Margins* for this editor's margins and indent."""
        from navigator.widgets.editor.margins_dialog import MarginsDialog

        margins = await MarginsDialog(self.editor.margins).execute(self.application)
        if margins is not None:
            self.editor.margins = margins

    # -- Alt+G -------------------------------------------------------------------------

    async def goto_line(self) -> None:
        """``GotoLine``: *Goto Line*, then the cursor to the line given, if one was."""
        from navigator.widgets.editor.goto_line_dialog import GotoLineDialog

        number = await GotoLineDialog().execute(self.application)
        if number is not None:
            self.editor.go_to_line(number)

    # -- Ctrl+P: the character table --------------------------------------------------

    async def ascii_table(self) -> None:
        """``ASCIITable``, then ``InputChar``: the character picked typed at the cursor.

        *ASCII Chart* in the ASCII glyph tier, typed as it shows it -- the
        VGA's glyph, ``│`` for 179 and ``☺`` for 1 -- the text being Unicode
        where DN's was bytes; 0, whose glyph is a blank, is a NUL.  The
        *Character Table* in any other tier, any character at all.
        """
        from navigator.widgets.shell.unicode_chart import pick_character

        char = await pick_character(self.application, self.editor.glyphs)
        if char is None:
            return
        self.editor.focus()
        self.editor.type_text(char)

    # -- ^K P / Shift+F8 ------------------------------------------------------------

    async def print_block(self) -> None:
        """``Print(On)`` (``EDITOR.PAS``): the block, as ``GetSelection`` gave it."""
        await self.print_lines(self.editor.block_lines())

    async def print_file(self) -> None:
        """``Print(Off)``, F8: the whole text as it stands, saved or not -- what the
        editor holds, ``FileLines``, not what is on disk.  A text ending in a line
        break has no empty line after it to print: that line is the reader's,
        not the text's, and DN's ``FileLines`` had none."""
        lines = list(self.editor.document.lines)
        if len(lines) > 1 and lines[-1] == "":
            lines.pop()
        await self.print_lines(lines)

    async def print_lines(self, lines: list[str]) -> None:
        """``Print``: *Print N lines?* (``dlED_PrintQuery``, ``mfYesNoConfirm``:
        *Confirm*), then *lines* to the printer.

        The spooler stands for DN's ``.PRN`` file and print manager
        (:mod:`navigator.lib.system.printing`), given the text as UTF-8 -- it is
        Unicode already, whatever the file's encoding.  Departures, for the
        spooler: a line ends in LF, not DN's CR LF, which it would print as a
        stray character; no form feed at the end (DN's ``#12``), as it ejects
        the page itself; and no *Printing* box with a gauge and Cancel, as one
        ``lp`` takes the whole text at once and there is nothing to count or
        stop part way.  A spooler that refuses -- no printer, no default
        destination -- says why.
        """
        from navigator.lib.system.printing import spool

        if not lines:
            return
        count = len(lines)
        answer = await Dialog(
            title=tr("Confirm"),
            prompt=tr_n("Print {n} line?", "Print {n} lines?", count),
            buttons="yes-no",
        ).execute(self.application)
        if answer is not True:
            return
        loop = asyncio.get_running_loop()
        problem = await loop.run_in_executor(None, spool, "\n".join(lines) + "\n")
        if problem is not None:
            await self._say(tr("Cannot print: {error}").format(error=problem))

    # -- Ctrl+F2 ------------------------------------------------------------------------

    async def save_all(self) -> None:
        """``cmSaveAll``: ``GlobalMessage(evCommand, cmSaveText)``, every editor saving.

        Every editor window on the desktop, this one first and the rest front
        to back, each saving as F2 does and saying why if it cannot -- the
        others go on.  A departure: only a text that has changed is written,
        where DN's ``SaveFile`` rewrote every one, unchanged or not, and moved
        each file's time for nothing.
        """
        desktop = self.parent
        windows = [self] + [
            window for window in reversed(desktop.windows() if desktop is not None else [])
            if isinstance(window, EditWindow) and window is not self
        ]
        for window in windows:
            if window.unsaved():
                await window.save_unsaved()

    async def save_unsaved(self) -> None:
        """What Ctrl+F2 asks of each editor window: its text written (a
        project's window writes each of its tabs')."""
        await self.save()

    # -- F3 and Shift+F2 ----------------------------------------------------------------

    async def load_text(self) -> None:
        """``cmLoadText``: another file into this window, DN's ``OpenFile``.

        A changed text is offered a save first (``AskSave``: Cancel keeps
        everything as it is).  Then *Open a File*, with *Open* for its OK, in
        the ``hsEditOpen`` history.  The text is taken in afresh, insert mode and
        no line drawing (``LoadFile``, :meth:`FileEditor.use_document`).

        Departures: the file being left has its record kept, and the one
        opened comes back as it was last left -- DN's ``OpenFile`` did neither
        (``MICROED.PAS:1262``), so a file came back only from F4; here the
        history is the same whichever way it is opened.  And a file that will
        not open is said and the window keeps its text, where DN closed the
        window.

        In SmartPad the pad is left as closing leaves it, saved unasked, and
        the window is an ordinary editor from then on (:meth:`_leave_smartpad`).
        """
        if self.must_ask() and not await self.ask_to_close():
            return
        path = await self._ask_file(tr("Open a File"), tr("~N~ame"), "edit_open", ok_text=tr("~O~pen"))
        if path is None:
            return
        from navigator.widgets.editor.loading import load_document

        try:
            document = await load_document(self.application, path)
        except OSError as error:
            await self._say(tr("Cannot open {path}: {error}").format(path=path, error=error.strerror or error))
            return
        if document is None:
            # Cancelled, or too large -- said already: the text stays.
            return
        shared = bool(self.views_of_text())
        if not shared:
            self.remember_history()
        self._leave_smartpad(path)
        self.find_bar.close()
        # With other windows on the text, this one alone goes to *path*.
        self.editor.use_document(path, document)
        if shared:
            self.use_set, self.unsent = None, False
        elif self.use_set is not None:
            # The copy from another drive is left with its file: what is open
            # now is *path*, saved where it is.
            from navigator.widgets.drives.use_file import let_go

            use, self.use_set = self.use_set, None
            self.unsent = False
            let_go(self.application, use)
        # The menu's choice was the file left's; the record may bring one back.
        self.editor.file_type = ""
        self.title = bind(lambda _o: self._title(), yielding=True)
        self.recall_history()
        self.editor.focus()

    async def save_as(self) -> None:
        """``SaveFileAs``: the text under a name asked in *Save File As*, ``hsEditSave``.

        An existing file is asked about first (``CheckForOver``) -- without the
        *Append* DN offered, a departure: appending the whole text to another
        file and then editing that file under its name left an editor showing
        less than was on disk, for the next F2 to throw away.  The window takes
        the new name and its title, and the text counts as saved.
        """
        path = await self._ask_file(tr("Save File As"), tr("~S~ave File As"), "edit_save")
        if path is None:
            return
        answer = await self._check_for_over(path, append=False)
        if answer is None:
            return
        _, restore = answer
        try:
            # A refusal offers *As root*, as F2's does.
            written = await self._write_or_root(path)
        finally:
            if restore is not None:
                try:
                    path.chmod(stat.S_IMODE(restore))
                except OSError:
                    pass
        if not written:
            return
        self._leave_smartpad(path)
        # The name is the text's: every window of it takes it.
        for window in (self, *self.views_of_text()):
            window.editor.path = path
            window.editor.lock_file()
            window.title = bind(lambda _o, w=window: w._title(), yielding=True)
        # An extension knows the text by its name (a language server's):
        # dropped under the old, made again under the new.
        self.editor.follow_extensions()
        if self.parent is not None:
            await self.emit(FileSaved(path))

    def _leave_smartpad(self, path: Path) -> None:
        """SmartPad's window, about to hold *path*: an ordinary editor from now on.

        Its title, edit history, the question on closing and ``FileSaved`` are
        an editor's again, and the next Alt+Q opens the pad afresh -- which
        finds its window by this flag, and would otherwise bring up *path* and
        stamp it.  The pad's file keeps what it had on disk.  The pad's own
        file chosen again changes nothing.

        A departure: DN's window stayed SmartPad after Open or Save as -- the
        other file then took the pad's place, saved unasked on closing and
        stamped by the next Alt+Q -- and its F3 asked ``AskSave`` first, where
        here the pad is saved unasked, as closing it is.
        """
        if self.smartpad and path != self.editor.path:
            self.smartpad = False

    # -- closing -----------------------------------------------------------------

    def unsaved(self) -> bool:
        """The text changed, or saved here and not yet on its own drive."""
        return self.editor.modified or self.unsent

    def must_ask(self) -> bool:
        """Whether closing would lose a change.  With other windows on the text
        (Window > *New view*) one of them is asked for all -- the first opened
        -- so Alt+X and *Close all*, which ask every window before closing
        any, ask once (and a No there closes the rest, :meth:`ask_to_close`)."""
        if not self.unsaved():
            return False
        return self.editor.buffer.views[0] is self.editor

    def request_close(self) -> None:
        """One window closed, as Esc and Ctrl+F4 ask: with another on the text
        it goes quietly, the text staying there; the last one asks."""
        if self.views_of_text():
            self.close()
            return
        super().request_close()

    @property
    def f10_menu(self) -> Any:
        """What F10 (and ^K^Q) drops while this window is active: the *Editor*
        menu.  DN's ``TEditWindow`` had ``dlgEditorMenu`` as a bar of its own
        inside its frame, which ``cmMenu`` reached before the main one
        (``Shell.on_open_menu``)."""
        return self.edit_menu

    def views_of_text(self) -> list[EditWindow]:
        """The other windows showing this window's text (Window > *New view*)."""
        return [view.parent for view in self.editor.siblings() if isinstance(view.parent, EditWindow)]

    async def ask_save(self) -> bool | None:
        """``dlQueryModified``'s question alone: True save, False don't, None cancel.

        The path cut to 30 (``Cut(EditName, 30)``) -- ``AskSave``, F3's, cut it
        and then passed the whole name, a slip not kept: both are cut here."""
        name = cut_path(str(self.editor.path)) if self.editor.path else tr("Untitled")
        return await Dialog(
            title=tr("Warning"),
            prompt=tr("File {name} was modified. Save?").format(name=name),
            buttons="yes-no-cancel",
        ).execute(self.application)

    async def ask_to_close(self) -> bool:
        """``dlQueryModified``: save, lose, or stay open -- SmartPad saves unasked.

        A text saved into its copy whose upload failed asks to upload it
        instead (:func:`~navigator.widgets.drives.use_file.offer_upload`).
        """
        if self.smartpad:
            return await self.save()
        if not self.editor.modified and self.use_set is not None:
            from navigator.widgets.drives.use_file import offer_upload

            return await offer_upload(self.application, self.use_set)
        answer = await self.ask_save()
        if answer is None:
            return False
        if answer is True:
            return await self.save()
        # No: the changes are let go, and the text's other windows with them,
        # so none of them asks again.
        for window in self.views_of_text():
            window.close()
        return True

    # -- the scroll bars -----------------------------------------------------------

    async def on_vbar_scroll(self, event: ScrollEvent) -> bool:
        """The vertical bar was worked: its value is the cursor's line."""
        editor = self.editor
        editor.buffer.seal()
        editor._go_column(event.value, editor.col)
        return True

    async def on_hbar_scroll(self, event: ScrollEvent) -> bool:
        """The horizontal scroll bar moved: the cursor to the column it names, on its line."""
        editor = self.editor
        editor.buffer.seal()
        editor._go_column(editor.line, event.value)
        return True


# The split preview (not DN's) is a pane, as a plugin's would be: registered
# once the window that shows panes exists.
from navigator.widgets.editor.preview_view import install as _install_preview  # noqa: E402

_install_preview()
