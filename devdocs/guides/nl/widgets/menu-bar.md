<!-- source: ca34f140d756 -->
# MenuBar

De rij menu's langs de bovenkant van het scherm: de `TMenuBar` van Turbo Vision. F10 of Alt+letter opent een menu.
Zijn menu's zijn [SubMenu's](#submenu-menuitem-en-menuline); elk bevat items, scheidingslijnen en verdere
submenu's.

![Een menubalk met zijn menu File geopend](../../en/widgets/shots/menu-bar.svg)

## In opmaak

Menu's worden als een boom geschreven. De inline vorm houdt elk item op één regel:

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

Geef elk submenu een `id`: zo vindt Python het (`main_menu.window`).
De items van File noemen nog geen opdracht, dus ze worden grijs getoond: geef elk de `command=` van een opdracht die
uw applicatie afhandelt, zoals het Python-voorbeeld hieronder doet.

## In Python

`MenuBar` en `SubMenu` delen dezelfde methoden om menu's te bouwen en te wijzigen. Een anker (`before=`, `after=`)
is een item, zijn Engelse opschrift zonder tildes, of een opdracht.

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

Een item is ingeschakeld zolang iets in de applicatie zijn opdracht kan uitvoeren: een blok `commands:`, of een
handler `on_<command>` op de widget met de focus of een van zijn ouders.

Items kunnen worden gewijzigd terwijl de applicatie draait:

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

## SubMenu, MenuItem en MenuLine

| Widget | Wat het is | De regels ervan |
|---|---|---|
| `SubMenu` | Een menuvak, op de balk of binnen een ander menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` wanneer een venster het aan de balk toevoegt |
| `MenuItem` | Eén item dat om een opdracht vraagt | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Een scheidingslijn | geen |

- Een item waarvan niets de opdracht nu kan uitvoeren is grijs; een item zonder `command` is in een menubalk altijd
  grijs (een [PopupMenu](popup-menu.md) beantwoordt het in plaats daarvan).
- `key` wordt alleen getoond zolang geen toetsentabel de opdracht bindt; een gebonden toets wordt van de binding
  afgelezen.
- Een ✓ naast een item is de `checks()` van de opdracht; `ticked: True` vinkt het hoe dan ook aan.

## Toetsen

| Toets | Wat het doet |
|---|---|
| F10 | Opent het eerste menu |
| Alt+letter | Opent het menu waarvan het opschrift die letter markeert |
| Left, Right | Het naburige menu |
| Up, Down, Home, End | Bewegen in het geopende menu |
| Enter, letter | Voert het gemarkeerde, of het met de letter aangeduide, item uit |
| Esc | Sluit het menu |

## Zie ook

- [`MenuBar` in de bibliotheekreferentie](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vensters en menu's](../10-windows-and-menus.md)
