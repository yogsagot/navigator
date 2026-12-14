# MenuBox

One open menu: a framed column of entries with one of them selected, painted as Turbo Vision's `TMenuBox.Draw`
paints it. A [MenuBar](menu-bar.md) drops one under its caption and a [PopupMenu](popup-menu.md) opens one
anywhere; a `MenuBox` is what they paint, and takes no keys of its own.

![A menu box titled "Edit", the second entry selected and one greyed](shots/menu-box.svg)

An application rarely makes a box itself: it writes the [SubMenu](menu-bar.md#submenu-menuitem-and-menuline) and
lets a bar or a popup open it. Make one directly to paint a menu that does not take the keyboard, such as a preview.

## In markup

What a box shows is a `SubMenu`'s entries; the box itself is made by whoever opens it:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## In Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` is the `(width, height)` a box for *menu* takes: the widest entry plus six, its key and two
spaces, never under ten; a row an entry and two for the frame. A box opened shorter than that scrolls, with `▲` and
`▼` on its frame where entries are hidden.

## Properties

| Name | Default | What it is |
|---|---|---|
| `menu` | `None` | The `SubMenu` shown; the constructor's first argument. |
| `current` | `-1` | The entry selected, an index into `entries()`; -1 for none. |
| `title` | `""` | A caption centred in the top frame; the box widens to hold it. |
| `footer` | `""` | A caption centred in the bottom frame. |
| `behind` | `None` | The widget whose point of view decides which entries are enabled. |
| `shadow` | `True` | It casts Turbo Vision's shadow. |

An entry is greyed when it is `disabled` or nothing can run its command from `behind`; a toggle that is on is ticked
`√`. Its parts for a stylesheet: `MenuBox::item` and `MenuBox::hotkey`, each with `:selected` and `:disabled`.

## Keys

None: the bar or popup that opened it moves `current` and chooses. `step(delta)`, `move(delta)` and `page(delta)`
are how they move it, skipping lines.

## See also

- [`MenuBox` in the reference](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Windows and menus](../10-windows-and-menus.md)
