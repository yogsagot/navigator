# MenuBar

The row of menus along the top of the screen: Turbo Vision's `TMenuBar`. F10 or Alt+letter pulls a menu down.
Its menus are [SubMenus](#submenu-menuitem-and-menuline); each holds items, separators and further submenus.

![A menu bar with its File menu pulled down](shots/menu-bar.svg)

## In markup

Menus are written as a tree. The inline form keeps each entry on one line:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Give every submenu an `id`: it is how Python finds it (`main_menu.window`).
The File items name no command yet, so they show greyed: give each the `command=` of one your application
handles, as the Python example below does.

## In Python

`MenuBar` and `SubMenu` share the same methods for building and changing menus. An anchor (`before=`, `after=`) is
an entry, its English caption without tildes, or a command.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

An item is enabled while something in the application can run its command: a `commands:` block, or an
`on_<command>` handler on the focused widget or one of its parents.

Entries can be changed while the application runs:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem and MenuLine

| Widget | What it is | Its lines |
|---|---|---|
| `SubMenu` | A menu box, on the bar or inside another menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` when a window adds it to the bar |
| `MenuItem` | One entry asking for a command | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | A separator | none |

- An item whose command nothing can run right now is greyed; an item with no `command` is always greyed in a menu
  bar (a [PopupMenu](popup-menu.md) answers it instead).
- `key` is shown only while no key table binds the command; a bound key is read off the binding.
- A ✓ beside an item is the command's `checks()`; `ticked: True` ticks it regardless.

## Keys

| Key | What it does |
|---|---|
| F10 | Pull down the first menu |
| Alt+letter | Pull down the menu whose caption marks that letter |
| Left, Right | The neighbouring menu |
| Up, Down, Home, End | Move in the open menu |
| Enter, letter | Run the highlighted, or the marked, item |
| Esc | Close the menu |

## See also

- [`MenuBar` in the reference](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Windows and menus](../10-windows-and-menus.md)
