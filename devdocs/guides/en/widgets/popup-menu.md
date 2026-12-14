# PopupMenu

A menu box opened on its own, anywhere, answering with the entry chosen: Turbo Vision's `TMenuPopup`, what DOS
Navigator ran to offer the drive letters over a panel. It runs as a dialog does: `execute()` returns the
`MenuItem` chosen, or None for Esc.

![A popup titled "Go to" with its Recent submenu open beside it](shots/popup-menu.svg)

Its entries need no command: the popup answers with the item, and the caller acts on it. An item that does name a
command is greyed while nothing can run it.

## In markup

The entries are a `SubMenu`, declared like any menu; the popup is made and run from Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Run it from a task the handler starts, never awaited inside the handler, and read the answer:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Properties

All are the constructor's: `PopupMenu(menu, x, y, *, ...)`.

| Argument | Default | What it is |
|---|---|---|
| `menu` | an empty `SubMenu` | The entries. |
| `x`, `y` | `0`, `0` | The box's top-left corner on the screen; moved back onto it if it would not fit. |
| `current` | `-1` | The entry selected when it opens; -1 for the first that can be. |
| `title`, `footer` | `""` | Captions in the box's top and bottom frame. |
| `behind` | `None` | The widget whose point of view decides whether an entry's command is enabled. |
| `keys` | `()` | Keys that close the box on the entry selected; `pressed` says which, `selected` where. |
| `buttons` | `("left",)` | The mouse buttons that choose; a context menu adds `"right"`. |
| `submenu` | `None` | `(index, current)`: a submenu of the first box to open at once, and its entry to select. |
| `hints` | `()` | What the key bar says while it is up, as `(label, caption)` pairs. |
| `help_topic` | `""` | What F1 shows when the entry selected names no topic. |

After it closes, `selected` is the index of the entry that was selected and `pressed` the key of `keys` that closed
it, or None. A box taller than the screen is cut to it and scrolls.

## Keys

| Key | What it does |
|---|---|
| Up, Down, Home, End | Move, skipping lines and wrapping round |
| PgUp, PgDn | A box's height, when it scrolls |
| Enter, the marked letter | Choose; a submenu opens beside its entry |
| Right, Left | Open the submenu selected; close the top box |
| Esc | Close the top box; the last answers None |
| F1 | Help: the selected entry's `help_topic` |

A click chooses what it is released on; a press outside every box closes the popup.

## See also

- [`PopupMenu` in the reference](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Windows and menus](../10-windows-and-menus.md)
