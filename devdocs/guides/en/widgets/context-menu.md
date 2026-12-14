# ContextMenu

A widget's own menu, opened where the user points at it: a right click, the Menu key or Shift+F10. A departure:
DOS Navigator and Turbo Vision had none. Two pieces: `ContextMenu`, a [SubMenu](menu-bar.md#submenu-menuitem-and-menuline)
declared as a child of the widget it belongs to, which never joins the menu bar; and `ContextMenuHost`, the mixin that
opens it in a [PopupMenu](popup-menu.md) and runs the command chosen from the host.

![A list in a window with its context menu open over a row](shots/context-menu.svg)

## In markup

A [Window](window.md) needs no mixin: its `local_menu` is the menu it opens. Name a `ContextMenu` child there, or a
`SubMenu` the bar also shows, so the two are one list:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

An [InputLine](input-line.md) has Cut, Copy, Paste, Clear and Select all of its own.

## In Python

Any other widget mixes in `ContextMenuHost` and holds a `ContextMenu` child:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

The chosen command runs from the host, not from whatever had the keyboard, so the host's `on_*` handlers and
`commands:` answer it.

## The hooks

A host may override these; each has a default.

| Method | Default | What it is |
|---|---|---|
| `context_menu()` | the first visible `ContextMenu` child | The menu to show now, or None for none. Override to build one that depends on what is under the pointer. |
| `prepare_context(x, y)` | nothing | Move the host's own cursor to a click, before the box opens. |
| `context_point()` | under the caret, else `(1, 1)` | Where the keyboard opens the box. |
| `context_focus` | `True` | Whether opening the menu gives the host the keyboard. |

A host that gives the right button another meaning returns None from `context_menu()` for a click.

Other code adds entries to every host of a class with `contribute(HostClass, add)`, where `add(host, menu)` adds
them; they are taken out again when the box closes, and `withdraw()` takes the contribution back.

## Keys

| Key | What it does |
|---|---|
| Right click | Prepare at the pointer, then open the menu there |
| Menu, Shift+F10 | The `ShowContextMenu` command: open it at `context_point()` |

In the box, the keys are a [PopupMenu](popup-menu.md)'s, and the right button chooses too.

## See also

- [`ContextMenu` in the reference](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Windows and menus](../10-windows-and-menus.md)
