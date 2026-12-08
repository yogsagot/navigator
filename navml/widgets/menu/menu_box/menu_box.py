"""One open submenu, painted the way Turbo Vision's ``TMenuBox.Draw`` does.

Every measurement here is ``MENUS.PAS``'s:

* **A box is framed one column in**: a space, the frame, the entries, the
  frame, a space -- ``' ┌─┐ '``, ``' │ │ '`` and ``' └─┘ '`` are its three
  line shapes, and a :class:`MenuLine` is ``' ├─┤ '``.
* **An entry's colour fills the whole row inside the frame**, so the
  selection bar runs from frame to frame; its caption starts at column 3, and
  its key is right-aligned three columns in from the far edge.  A submenu gets
  ``►`` where the key would go, and its ``key_command``'s key, if it has one,
  just before the arrow (a departure: Turbo Vision's submenus had no key).
* **A toggle that is on is ticked** in the column between the frame and the
  caption -- ``√``, or ``+`` with no Unicode -- which Turbo Vision left blank,
  so a tick costs no width.  Whether it is on is the command's to say, through
  :meth:`navkit.widget.Widget.checks` -- or the item's own ``ticked``, for a
  popup's choice that has no command.
* **Width is the widest entry plus six**, plus the key and two spaces, or plus
  three for a submenu's arrow; never under ten.  Height is one row per entry
  and two for the frame.
* **A box can carry a title** centred in its top frame, `` Bookmarks ``, as a
  dialog's is -- a departure: Turbo Vision's boxes had none, but a popup
  standing alone (the bookmarks' box) has no bar entry to say what it is.
  The box is widened to hold it.  A **footer** sits in the bottom frame the
  same way (a drop menu's destination), widening the box too.

**A box opened shorter than that scrolls** -- a departure: Turbo Vision's
boxes never had more entries than the screen had rows, but a popup listing
the user's own entries (the bookmarks) can.  The rows inside the frame show a
window of the entries that always holds the selection, and the frame carries
the scroll bar's ``▲`` or ``▼`` where entries are hidden above or below.  A
box at its measured height never scrolls, so every menu of the bar is
painted exactly as before.

The frame uses the widget's ``border`` like any other frame, so a terminal
with no box-drawing characters gets ``+-+`` rather than replacement boxes.

**An entry's tooltip is its own** ``tooltip`` (markup ``tooltip:``), shown
while the mouse rests on its row -- a departure: Turbo Vision's boxes had
none, and DN's menus no hint line.  Most entries leave it empty, their
caption saying enough.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from navkit.bidi import display_width, fit_cells
from navkit import commands
from navkit.glyphs import GLYPHS_ASCII, GLYPHS_UNICODE, SCROLLBARS
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.tooltip import lines
from navkit.widget import Widget

from navml.widgets.dialog.control.control import parse_shortcut, shortcut_runs
from navml.widgets.menu.menu_item.menu_item import MenuItem, MenuNode
from navml.widgets.menu.menu_line.menu_line import MenuLine
from navml.widgets.menu.sub_menu.sub_menu import SubMenu

if TYPE_CHECKING:
    from navkit.application import Application


class MenuBox(Widget):
    """A framed column of entries, one of them selected."""

    #: An entry's row and its marked letter.  Both take ``:selected`` and
    #: ``:disabled``, which are the four combinations the Colors dialog's
    #: *Menus* group has a slot for.
    parts = ("item", "hotkey")

    #: A dropped box casts Turbo Vision's shadow, as every menu box did.
    shadow: bool = True

    #: What ticks a toggle that is on, and its ASCII stand-in -- the same two
    #: characters Navigator's panel tags a file with.
    CHECK = "√"
    CHECK_ASCII = "+"

    #: Which entry is selected, as an index into :meth:`entries`; -1 for none.
    current: int = reactive(-1)

    def __init__(self, menu: SubMenu | None = None, *, title: str = "", footer: str = "",
                 **kwargs: Any) -> None:
        super().__init__(**kwargs)
        #: The submenu this box shows.
        self.menu = menu
        #: The caption centred in the top frame; empty for none.
        self.title = title
        #: The caption centred in the bottom frame; empty for none.
        self.footer = footer
        #: The widget whose point of view decides what is enabled -- the one
        #: that had the keyboard before the menu took it.  Set by whoever
        #: opens the box; None asks from wherever the focus is.
        self.behind: Widget | None = None
        #: The first entry shown, when there are more than the box has rows
        #: for.  Not reactive: :meth:`scroll` derives it from :attr:`current`
        #: while painting, which is why it is never assigned from outside.
        self.top = 0

    def layout(self, width: int, height: int) -> None:
        """Keep the size it was opened with.

        A box is measured from its entries and placed by whoever opens it;
        ``Widget.add`` would otherwise lay it out into its parent's size the
        moment it joined, and a menu layer covers the whole screen.
        """

    def entries(self) -> list[MenuNode]:
        """The entries of the menu shown, or none without one."""
        return self.menu.entries() if self.menu is not None else []

    @staticmethod
    def measure(menu: SubMenu, app: Application | None = None,
                behind: Widget | None = None, title: str = "",
                footer: str = "") -> tuple[int, int]:
        """The ``(width, height)`` a box for *menu* takes, as ``TMenuBox.Init``,
        widened to hold *title* and *footer* between the frame's corners."""
        width = max([10] + [display_width(text) + 8 for text in (title, footer) if text])
        height = 2
        for entry in menu.entries():
            height += 1
            if isinstance(entry, MenuLine):
                continue
            length = display_width(parse_shortcut(entry.text)[0]) + 6
            key = key_caption(entry, app, behind)
            if isinstance(entry, SubMenu):
                length += 3 + (display_width(key) + 1 if key else 0)
            elif key:
                length += display_width(key) + 2
            width = max(width, length)
        return width, height

    # -- what an entry is --------------------------------------------------------

    def enabled(self, entry: MenuNode) -> bool:
        """Whether choosing *entry* would do anything.

        Not if it is ``disabled``; otherwise a submenu always opens, and an
        item runs when its command would.
        """
        if entry.disabled:
            return False
        if isinstance(entry, SubMenu):
            return True
        if not isinstance(entry, MenuItem) or entry.command is None:
            return False
        app = self.application
        return app is not None and app.command_enabled(entry.command, self.behind)

    def checked(self, entry: MenuNode) -> bool:
        """Whether *entry* is a toggle that is on now, or ticked by hand."""
        if isinstance(entry, MenuItem) and entry.ticked:
            return True
        if not isinstance(entry, MenuItem) or entry.command is None:
            return False
        app = self.application
        return app is not None and app.command_checked(entry.command, self.behind) is True

    def selectable(self, index: int) -> bool:
        """Every entry but a line can hold the selection, a disabled one too."""
        entries = self.entries()
        return 0 <= index < len(entries) and not isinstance(entries[index], MenuLine)

    def step(self, delta: int) -> None:
        """Move the selection by one, skipping lines and wrapping round."""
        entries = self.entries()
        if not entries:
            return
        index = self.current
        for _ in entries:
            index = (index + delta) % len(entries)
            if self.selectable(index):
                self.current = index
                return

    def head(self) -> int:
        """Rows inside the top frame that are not entries: none here; a
        popup's filter line (:class:`~navml.widgets.menu.popup_menu.PopupBox`)."""
        return 0

    def rows(self) -> int:
        """How many entries fit inside the frame."""
        return max(0, self.height - 2 - self.head())

    def scroll(self) -> int:
        """Move :attr:`top` the least that shows the selection; the new top.

        Clamped too, so a box that has room for every entry shows them from
        the first, and one that loses entries does not leave rows empty.
        """
        count, rows = len(self.entries()), self.rows()
        top = self.top
        if 0 <= self.current < count:
            top = min(top, self.current)
            top = max(top, self.current - rows + 1)
        self.top = max(0, min(top, count - rows))
        return self.top

    def page(self, delta: int) -> None:
        """PgUp/PgDn: the selection a box's height up (-1) or down (1)."""
        self.move(delta * max(1, self.rows() - 1))

    def move(self, delta: int) -> None:
        """The selection *delta* entries on, not wrapping round as :meth:`step` does.

        It stops at the first or last entry that can hold it, skipping lines
        towards where it was going and back if there is none that way.
        """
        entries = self.entries()
        if not entries or delta == 0:
            return
        target = max(0, min(len(entries) - 1, self.current + delta))
        direction = 1 if delta > 0 else -1
        for index in (*range(target, -1 if direction < 0 else len(entries), direction),
                      *range(target, len(entries) if direction < 0 else -1, -direction)):
            if self.selectable(index):
                self.current = index
                return

    def tooltip_at(self, x: int, y: int) -> str:
        """The tooltip of the entry on row *y*, inside the frame; else the box's."""
        index = self.entry_at(y)
        if index >= 0 and 2 <= x < self.width - 2:
            return self.hint(self.entries()[index])
        return super().tooltip_at(x, y)

    def hint(self, entry: MenuNode) -> str:
        """What *entry* says of itself: its tooltip, and, while it is greyed,
        why -- the command's ``refusal`` (:func:`navkit.commands.disabled_reason`)."""
        reason = ""
        if isinstance(entry, MenuItem) and entry.command is not None and not entry.disabled:
            app = self.application
            if app is not None and not app.command_enabled(entry.command, self.behind):
                reason = app.command_disabled_reason(entry.command, self.behind)
        return lines(entry.tooltip, reason)

    def entry_at(self, row: int) -> int:
        """The entry on *row* of this box, or -1 for the frame."""
        index = row - 1 - self.head()
        if not 0 <= index < self.rows():
            return -1
        index += self.scroll()
        return index if 0 <= index < len(self.entries()) else -1

    # -- painting ---------------------------------------------------------------

    def render(self, surface: Surface) -> None:
        width, normal = self.width, self.style
        tl, tr, bl, br, horizontal, vertical = self.box_charset()
        left_tee, right_tee = self.box_joins()[:2]
        arrow = SCROLLBARS["dos" if self.glyphs >= GLYPHS_UNICODE else "ascii"][3]
        check = self.CHECK if self.glyphs > GLYPHS_ASCII else self.CHECK_ASCII

        def frame_line(y: int, ends: tuple[str, str], middle: str, style) -> None:
            surface.draw_text(0, y, " " + ends[0], normal)
            surface.draw_text(2, y, middle * max(0, width - 4), style)
            surface.draw_text(width - 2, y, ends[1] + " ", normal)

        entries = self.entries()
        top, rows, head = self.scroll(), self.rows(), self.head()
        frame_line(0, (tl, tr), horizontal, normal)
        if self.title and width >= 8:
            label = fit_cells(f" {self.title} ", width - 6)
            surface.draw_text((width - display_width(label)) // 2, 0, label, normal)
        for index in range(top, min(len(entries), top + rows)):
            entry = entries[index]
            y = index - top + 1 + head
            if isinstance(entry, MenuLine):
                frame_line(y, (left_tee, right_tee), horizontal, normal)
                continue
            states = {"selected": index == self.current,
                      "disabled": not self.enabled(entry)}
            row = self.part_style("item", **states)
            frame_line(y, (vertical, vertical), " ", row)
            if self.checked(entry):
                surface.draw_text(2, y, check, row)
            caption, start, _ = parse_shortcut(entry.text)
            surface.draw_runs(3, y, shortcut_runs(
                caption, start, row, self.part_style("hotkey", **states)), max(0, width - 6))
            key = key_caption(entry, self.application, self.behind)
            if isinstance(entry, SubMenu):
                # A cell, not text: it points the way the box opens, so it
                # is mirrored with the screen when that is right-to-left.
                surface.set_cell(width - 4, y, arrow, row)
                if key:
                    surface.draw_text(width - 5 - display_width(key), y, key, row)
            elif key:
                surface.draw_text(width - 3 - display_width(key), y, key, row)
        bottom = min(len(entries), rows) + 1 + head
        frame_line(bottom, (bl, br), horizontal, normal)
        if self.footer and width >= 8:
            label = fit_cells(f" {self.footer} ", width - 6)
            surface.draw_text((width - display_width(label)) // 2, bottom, label, normal)
        if width >= 6:
            bars = SCROLLBARS["dos" if self.glyphs >= GLYPHS_UNICODE else "ascii"]
            if top > 0:
                surface.draw_text(width - 4, 0, bars[0], normal)
            if top + rows < len(entries):
                surface.draw_text(width - 4, bottom, bars[1], normal)


def key_caption(item: MenuItem | SubMenu, app: Application | None,
                behind: Widget | None) -> str:
    """The key shown beside *item*: its live binding, else DOS Navigator's.

    A bound key is read off the key tables, so a menu can never claim a key
    that does something else; an entry nobody has bound yet shows the key the
    original gave it, which is also the key it will get.  A submenu's is its
    ``key_command``'s.
    """
    command = item.key_command if isinstance(item, SubMenu) else item.command
    if app is not None and command is not None:
        key = commands.key_for(app, command, behind)
        if key is not None:
            return commands.key_label(key)
    return item.key
