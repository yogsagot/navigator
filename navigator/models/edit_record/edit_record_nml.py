# navml: generated
"""Generated from ``edit_record.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

from navkit.database import Field as _Field
from navkit.database import Index as _Index
from navigator.models.file_record import FileRecord    # edit_record.nml:1

__navml_component__ = "EditRecord"

__all__ = ["EditRecord"]


class EditRecord(FileRecord):    # edit_record.nml:18
    """A file once edited, and how its editor was left: DN's ``TEditRecord``.

    ``StoreEditInfo`` (``HISTRIES.PAS``) wrote one when an editor closed and
    ``EditFile`` (``DNUTIL.PAS``) read it back.  ``fPos`` is the cursor
    (``line``, ``col``), ``fDelta`` the scroll (``top``, ``left``), ``InsMode``
    the opposite of ``overwrite``, ``VertBlock`` ``vertical_blocks``, ``fMarks``
    ``marks``, ``HiLite`` ``highlight``, ``fBlockStart``/``fBlockEnd`` ``block``
    and ``fBlockVisible`` the opposite of ``block_hidden``; ``fHiliteLine``,
    ``fHiliteColumn``, ``fAutoIndent``, ``fAutoJustify``, ``fAutoBrackets``,
    ``fLeftSide``, ``fRightSide`` and ``fInSide`` are the fields of their names.
    Those last eight are None in a record written before they were kept, which
    reads as *not recorded*: the editor keeps what the Editor setup gave it.
    Auto wrap, Backspace unindents, Optimal fill, Hidden characters and the
    draw mode were not in DN's record and are not here: each editor is seeded
    with them from the setup.
    """

    #: The document this class was generated from.
    __navml_source__ = "edit_record.nml"
    __table__ = "edit_history"
    __fields__ = (
        _Field("path", str, ''),    # edit_record.nml:21
        _Field("pinned", bool, False),    # edit_record.nml:23
        _Field("seq", int, 0),    # edit_record.nml:25
        _Field("used", float, 0.0),    # edit_record.nml:28
        _Field("zoomed", bool, True),    # edit_record.nml:30
        _Field("x", int, 0),    # edit_record.nml:32
        _Field("y", int, 0),    # edit_record.nml:34
        _Field("width", int, 0),    # edit_record.nml:36
        _Field("height", int, 0),    # edit_record.nml:38
        _Field("desk_width", int, 0),    # edit_record.nml:40
        _Field("desk_height", int, 0),    # edit_record.nml:42
        _Field("line", int, 0),    # edit_record.nml:44
        _Field("col", int, 0),    # edit_record.nml:46
        _Field("top", int, 0),    # edit_record.nml:48
        _Field("left", int, 0),    # edit_record.nml:50
        _Field("overwrite", bool, False),    # edit_record.nml:52
        _Field("vertical_blocks", bool, False),    # edit_record.nml:54
        _Field("highlight", bool, True),    # edit_record.nml:56
        _Field("file_type", str, ''),    # edit_record.nml:59
        _Field("marks", str, ''),    # edit_record.nml:61
        _Field("block", str, ''),    # edit_record.nml:65
        _Field("block_hidden", bool, False),    # edit_record.nml:67
        _Field("highlight_line", bool, None, null=True),    # edit_record.nml:69
        _Field("highlight_column", bool, None, null=True),    # edit_record.nml:71
        _Field("auto_indent", bool, None, null=True),    # edit_record.nml:73
        _Field("justify_on_wrap", bool, None, null=True),    # edit_record.nml:75
        _Field("auto_brackets", bool, None, null=True),    # edit_record.nml:77
        _Field("left_margin", int, None, null=True),    # edit_record.nml:79
        _Field("right_margin", int, None, null=True),    # edit_record.nml:81
        _Field("paragraph", int, None, null=True),    # edit_record.nml:83
        _Field("insert_tabs", bool, None, null=True),    # edit_record.nml:86
        _Field("line_numbers", bool, None, null=True),    # edit_record.nml:88
        _Field("soft_wrap", bool, None, null=True),    # edit_record.nml:90
        _Field("preview", bool, None, null=True),    # edit_record.nml:94
        _Field("preview_width", int, None, null=True),    # edit_record.nml:97
        _Field("pane", str, None, null=True),    # edit_record.nml:100
        _Field("pane_width", int, None, null=True),    # edit_record.nml:102
    )
    __indexes__ = (
        _Index("by_path", ('path',), unique=True),    # edit_record.nml:103
        _Index("by_seq", ('seq',)),    # edit_record.nml:104
    )

    #: What the table is made from, and the fingerprint _navml_schema
    #: keeps of it: a database whose row matches is never examined.
    __ddl__ = (
        'CREATE TABLE "edit_history" ("id" INTEGER PRIMARY KEY, "path" TEXT NOT NULL DEFAULT \'\', "pinned" INTEGER NOT NULL DEFAULT 0, "seq" INTEGER NOT NULL DEFAULT 0, "used" REAL NOT NULL DEFAULT 0.0, "zoomed" INTEGER NOT NULL DEFAULT 1, "x" INTEGER NOT NULL DEFAULT 0, "y" INTEGER NOT NULL DEFAULT 0, "width" INTEGER NOT NULL DEFAULT 0, "height" INTEGER NOT NULL DEFAULT 0, "desk_width" INTEGER NOT NULL DEFAULT 0, "desk_height" INTEGER NOT NULL DEFAULT 0, "line" INTEGER NOT NULL DEFAULT 0, "col" INTEGER NOT NULL DEFAULT 0, "top" INTEGER NOT NULL DEFAULT 0, "left" INTEGER NOT NULL DEFAULT 0, "overwrite" INTEGER NOT NULL DEFAULT 0, "vertical_blocks" INTEGER NOT NULL DEFAULT 0, "highlight" INTEGER NOT NULL DEFAULT 1, "file_type" TEXT NOT NULL DEFAULT \'\', "marks" TEXT NOT NULL DEFAULT \'\', "block" TEXT NOT NULL DEFAULT \'\', "block_hidden" INTEGER NOT NULL DEFAULT 0, "highlight_line" INTEGER, "highlight_column" INTEGER, "auto_indent" INTEGER, "justify_on_wrap" INTEGER, "auto_brackets" INTEGER, "left_margin" INTEGER, "right_margin" INTEGER, "paragraph" INTEGER, "insert_tabs" INTEGER, "line_numbers" INTEGER, "soft_wrap" INTEGER, "preview" INTEGER, "preview_width" INTEGER, "pane" TEXT, "pane_width" INTEGER)',
        'CREATE UNIQUE INDEX "edit_history_by_path" ON "edit_history" ("path")',
        'CREATE INDEX "edit_history_by_seq" ON "edit_history" ("seq")',
    )
    __schema__ = "b050b5cad6ca1be0"

    id: int | None

    #: The absolute path: the record's ``fName`` without its flag.
    path: str    # edit_record.nml:21

    #: The flag: a pinned record is never evicted or deleted.
    pinned: bool    # edit_record.nml:23

    #: The order: larger is newer, and the list comes newest first.
    seq: int    # edit_record.nml:25

    #: When the file was last viewed or edited, by ``time.time()``; 0 for a
    #: record from before this was kept.  A departure: DN's record kept no time.
    used: float    # edit_record.nml:28

    #: The window, ``fOrigin``/``fSize``, on a desktop ``fDeskSize`` big.
    zoomed: bool    # edit_record.nml:30

    #: The window's left column on that desktop.
    x: int# edit_record.nml:32

    #: The window's top row on that desktop.
    y: int# edit_record.nml:34

    #: The window's width.
    width: int    # edit_record.nml:36

    #: The window's height.
    height: int    # edit_record.nml:38

    #: ``fDeskSize``: the width of the desktop the rectangle was on.
    desk_width: int    # edit_record.nml:40

    #: ``fDeskSize``: the height of the desktop the rectangle was on.
    desk_height: int    # edit_record.nml:42

    #: ``fPos``: the cursor's line.
    line: int    # edit_record.nml:44

    #: ``fPos``: the cursor's column.
    col: int    # edit_record.nml:46

    #: ``fDelta``: the first line shown.
    top: int    # edit_record.nml:48

    #: ``fDelta``: the columns scrolled to the left.
    left: int    # edit_record.nml:50

    #: Whether the editor was typing over: the opposite of ``InsMode``.
    overwrite: bool    # edit_record.nml:52

    #: ``VertBlock``: whether blocks were marked as columns.
    vertical_blocks: bool    # edit_record.nml:54

    #: ``HiLite``: Editor > Options > *Syntax highlight*.
    highlight: bool    # edit_record.nml:56

    #: *File type*: the lexer chosen for the text, ``none``, or empty for
    #: ``highlight.ini``'s choice.  DN chose by ``DN.HGL``'s masks alone.
    file_type: str    # edit_record.nml:59

    #: ``fMarks``: markers 1 to 9 as ``line:col``, comma-separated, empty where unset.
    marks: str    # edit_record.nml:61

    #: ``fBlockStart``/``fBlockEnd``: the stream block as ``line:col-line:col``,
    #: a column block's two corners (screen cells) as ``|line:col-line:col``,
    #: empty for none.
    block: str    # edit_record.nml:65

    #: Whether the block was hidden: the opposite of ``fBlockVisible``.
    block_hidden: bool    # edit_record.nml:67

    #: ``fHiliteLine``: whether the cursor's line was highlighted.
    highlight_line: bool | None    # edit_record.nml:69

    #: ``fHiliteColumn``: whether the cursor's column was highlighted.
    highlight_column: bool | None    # edit_record.nml:71

    #: ``fAutoIndent``: whether a new line took the one above's indent.
    auto_indent: bool | None    # edit_record.nml:73

    #: ``fAutoJustify``: whether the line a wrap left was widened to the margin.
    justify_on_wrap: bool | None    # edit_record.nml:75

    #: ``fAutoBrackets``: whether an opening bracket typed its closing one.
    auto_brackets: bool | None    # edit_record.nml:77

    #: ``fLeftSide``: the left margin.
    left_margin: int | None    # edit_record.nml:79

    #: ``fRightSide``: the right margin.
    right_margin: int | None    # edit_record.nml:81

    #: ``fInSide``: the paragraph indent.
    paragraph: int | None    # edit_record.nml:83

    #: *Tab characters* (not DN's, nor in its record): None in a record from
    #: before it was kept, which leaves the setup's or the mask's value.
    insert_tabs: bool | None    # edit_record.nml:86

    #: *Line numbers* (not DN's): None in a record from before it was kept.
    line_numbers: bool | None    # edit_record.nml:88

    #: *Soft wrap* (not DN's): None in a record from before it was kept.
    soft_wrap: bool | None    # edit_record.nml:90

    #: *Split preview* and its width in columns, 0 for half (not DN's):
    #: None in a record from before it was kept.  Written no more: a record
    #: from before panes is read with them (:attr:`pane`).
    preview: bool | None    # edit_record.nml:94

    #: The split preview's width in columns, 0 for half; None in a record from
    #: before it was kept.  Written no more, as :attr:`preview`.
    preview_width: int | None    # edit_record.nml:97

    #: The pane shown beside the text (not DN's: ``navigator.widgets.editor.panes``),
    #: "" for none; None in a record from before panes.
    pane: str | None    # edit_record.nml:100

    #: The pane's width in columns, 0 for half; None in a record from before panes.
    pane_width: int | None    # edit_record.nml:102
