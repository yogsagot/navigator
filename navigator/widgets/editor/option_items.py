"""What the editor's and the viewer's option strips show (``navml``'s ``OptionStrip``).

A departure, as the strip is: DN showed these options only as the ``On``/``Off``
of the Editor menu's key column.  Switches are spelled by the glyph tier the
window may draw with -- a word on a plain terminal, a symbol on a Unicode one, a
Font Awesome icon on a Nerd Font (:mod:`navigator.lib.appearance.icons`) -- and values (the
viewer's mode, the encoding, the file type) are always words.  The symbols were
chosen from what JetBrainsMono Nerd Font carries, so none falls back to another
font: ``⎀`` and ``↵`` gave way to ``⌶`` and ``↩`` for that reason.
"""

from __future__ import annotations

from typing import Any

from navkit.glyphs import GLYPHS_NERD
from navkit.i18n import tr
from navml.widgets.option_strip import OptionItem, option_label

from navigator.lib import highlight

from navigator.lib.appearance import icons
from navigator.lib import viewer as viewer_model
from navigator.lib.viewer import registry
from navigator.widgets.editor.commands import (
    ChooseFileType,
    SwitchBlock,
    SwitchBrackets,
    SwitchHiddenChars,
    SwitchHighLight,
    SwitchIndent,
    SwitchInsert,
    SwitchPreview,
    SwitchSave,
    SwitchTabs,
)
from navigator.widgets.viewer.commands import ChooseEncoding, HexMode, SwitchRendered, Unwrap

#: Each switch's spelling at the Unicode and the Nerd tier; the word for a
#: plain terminal is the caller's, so the catalogue extraction finds it.
STREAM_BLOCKS = ("↔", icons.OPTION_STREAM_BLOCKS)
COLUMN_BLOCKS = ("↕", icons.OPTION_COLUMN_BLOCKS)
INSERT = ("⌶", icons.OPTION_INSERT)
INDENT = ("⇥", icons.OPTION_INDENT)
TABS = ("↹", icons.OPTION_TABS)
WRAP = ("↩", icons.OPTION_WRAP)
BRACKETS = ("()", icons.OPTION_BRACKETS)
HIGHLIGHT = ("§", icons.OPTION_HIGHLIGHT)
HIDDEN = ("¶", icons.OPTION_HIDDEN)
#: The Markdown mark, ``M↓``, and a tag for HTML.
MARKDOWN = ("M↓", icons.OPTION_MARKDOWN)
HTML = ("</>", icons.OPTION_HTML)
#: ANSI art: shades of a block, as the art is drawn with.
ANSI = ("▓▒", icons.OPTION_ANSI)
IMAGE = ("Img", icons.OPTION_IMAGE)
#: The editor's split preview: two columns side by side.
PREVIEW = ("‖", icons.OPTION_PREVIEW)


def _type_label(widget: Any) -> str:
    """The file type in effect, with its icon before it at the Nerd tier: the
    file's own while the type is automatic, the chosen type's once one is
    picked from *File type* (a text file's for ``plain``)."""
    label = highlight.file_type_label(widget.file_type, widget.lexer_name)
    if widget.glyphs < GLYPHS_NERD or widget.path is None:
        return label
    if widget.file_type == highlight.NONE:
        icon = icons.icon_for_masks(("*.txt",))
    elif widget.file_type:
        icon = icons.icon_for_masks(highlight.file_type_masks(widget.file_type))
    else:
        icon = icons.icon_for(widget.path.name, False)
    return f"{icon} {label}"


def _previewable(editor: Any) -> bool:
    """Whether *editor*'s text is one the split preview renders."""
    from navigator.widgets.editor.preview_view import preview_format

    _ = editor.revision  # a Save as may give the text another name
    return bool(preview_format(editor.path))


def preview_option(editor: Any) -> OptionItem:
    """*Split preview*, a departure: shown only for a text it renders, lit
    while the preview is on."""
    return OptionItem(SwitchPreview,
                      lambda: option_label(tr("Split"), PREVIEW, editor.glyphs) if _previewable(editor) else "",
                      tooltip=lambda: tr("Show a Markdown or HTML text rendered beside itself"))


#: What else the editor's strip shows, after its own switches and before the
#: file type: ``(make, owner)``, ``make(editor) -> OptionItem | None``.
EDITOR_OPTIONS: list[tuple[Any, str]] = []


def add_editor_option(make: Any, *, owner: str = "") -> Any:
    """``make(editor)`` asked for an item each time an editor window builds its
    strip -- None for none -- shown after the editor's own switches; the entry,
    for :func:`remove_editor_option`."""
    entry = (make, owner)
    EDITOR_OPTIONS.append(entry)
    return entry


def remove_editor_option(entry: Any) -> None:
    """Take back an :func:`add_editor_option`; nothing if it is gone already."""
    if entry in EDITOR_OPTIONS:
        EDITOR_OPTIONS.remove(entry)


def _added_options(editor: Any) -> list[OptionItem]:
    """What :data:`EDITOR_OPTIONS` give *editor*; one that raises is reported and left out."""
    from navkit.hooks import HOOKS

    found = []
    for make, owner in list(EDITOR_OPTIONS):
        try:
            item = make(editor)
        except Exception as error:
            HOOKS.report(error, f"editor option of {owner or 'Navigator'}")
            continue
        if item is not None:
            found.append(item)
    return found


def editor_items(editor: Any) -> tuple[OptionItem, ...]:
    """The editor's: Insert/Overwrite, the block's kind, Autoindent, Auto wrap,
    AutoBrackets, Syntax highlight, Hidden characters, what is added
    (:func:`add_editor_option`: Split preview, for Markdown and HTML), and the file type.

    The block's kind is the info line's ``(↔)``/``(↕)`` moved here, lit under
    *Vertical blocks*.  The info line shows it again while the strip is
    switched off."""
    def switch(command: Any, word: Any, spellings: tuple[str, str], tooltip: Any) -> OptionItem:
        return OptionItem(command, lambda: option_label(word(), spellings, editor.glyphs), tooltip=tooltip)

    def block_label() -> str:
        if editor.vertical_blocks:
            return option_label("|", COLUMN_BLOCKS, editor.glyphs)
        return option_label("-", STREAM_BLOCKS, editor.glyphs)

    return (
        switch(SwitchInsert, lambda: tr("Ovr") if editor.overwrite else tr("Ins"), INSERT,
               lambda: tr("Insert or overwrite")),
        OptionItem(SwitchBlock, block_label, tooltip=lambda: tr("Line or column blocks")),
        switch(SwitchIndent, lambda: tr("Indent"), INDENT, lambda: tr("Indent new lines automatically")),
        # Shown only while on: the strip keeps its width, and the scroll bar
        # beside it its room, for the files that never want a tab.
        OptionItem(SwitchTabs, lambda: option_label(tr("Tab"), TABS, editor.glyphs) if editor.insert_tabs else "",
                   tooltip=lambda: tr("Tab types tab characters")),
        switch(SwitchSave, lambda: tr("Wrap"), WRAP, lambda: tr("Wrap lines at the right margin")),
        switch(SwitchBrackets, lambda: tr("Brk"), BRACKETS, lambda: tr("Close brackets automatically")),
        switch(SwitchHighLight, lambda: tr("Hi"), HIGHLIGHT, lambda: tr("Highlight the syntax")),
        switch(SwitchHiddenChars, lambda: tr("Show"), HIDDEN, lambda: tr("Show hidden characters")),
        # What is added (the split preview's *Split*, a departure).
        *_added_options(editor),
        OptionItem(ChooseFileType, lambda: _type_label(editor), lit=lambda: False,
                   tooltip=lambda: tr("File type for highlighting")),
    )


def _format_label(viewer: Any) -> str:
    """Markup view's switch, spelled for the format it renders."""
    format = viewer.render_format
    if format == "image":
        return option_label(tr("Img"), IMAGE, viewer.glyphs)
    if format == "html":
        return option_label(tr("HTML"), HTML, viewer.glyphs)
    if format == "ansi":
        return option_label(tr("ANSI"), ANSI, viewer.glyphs)
    added = registry.MARKUP_FORMATS.get(format)
    if added is not None:
        return option_label(added.short or added.label, MARKDOWN, viewer.glyphs)
    return option_label(tr("MD"), MARKDOWN, viewer.glyphs)


def viewer_items(viewer: Any) -> tuple[OptionItem, ...]:
    """The viewer's: the mode, Wrap, Syntax highlight, Hidden characters, the
    encoding, the file type and Markup view (``MD``, ``HTML``, ``ANSI`` or a plugin format's)."""
    def switch(command: Any, word: Any, spellings: tuple[str, str], tooltip: Any) -> OptionItem:
        return OptionItem(command, lambda: option_label(word(), spellings, viewer.glyphs), tooltip=tooltip)

    def mode() -> str:
        return {"hex": tr("Hex"), "dump": tr("Dump")}.get(viewer.mode) or tr("Text")

    def encoding() -> str:
        return dict(viewer_model.ENCODINGS).get(viewer.encoding, viewer.encoding).split()[0]

    return (
        OptionItem(HexMode, mode, lit=lambda: False, tooltip=lambda: tr("View as text, hex or dump")),
        switch(Unwrap, lambda: tr("Wrap"), WRAP, lambda: tr("Wrap long lines")),
        switch(SwitchHighLight, lambda: tr("Hi"), HIGHLIGHT, lambda: tr("Highlight the syntax")),
        switch(SwitchHiddenChars, lambda: tr("Show"), HIDDEN, lambda: tr("Show hidden characters")),
        OptionItem(ChooseEncoding, encoding, lit=lambda: False, tooltip=lambda: tr("Character encoding")),
        OptionItem(ChooseFileType, lambda: _type_label(viewer), lit=lambda: False,
                   tooltip=lambda: tr("File type for highlighting")),
        # Last, so a short frame -- hex mode's long info line -- drops it
        # first: it is greyed there anyway.
        OptionItem(SwitchRendered, lambda: _format_label(viewer),
                   tooltip=lambda: tr("Show the markup rendered")),
    )
