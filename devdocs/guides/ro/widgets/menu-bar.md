<!-- source: ca34f140d756 -->
# MenuBar

Rândul de meniuri din partea de sus a ecranului: `TMenuBar` din Turbo Vision. F10 sau Alt+literă deschide un meniu.
Meniurile sale sunt [SubMenus](#submenu-menuitem-și-menuline); fiecare conține elemente, separatoare și alte
submeniuri.

![O bară de meniu cu meniul File deschis](../../en/widgets/shots/menu-bar.svg)

## În marcaj

Meniurile se scriu ca un arbore. Forma pe un rând păstrează fiecare intrare pe o singură linie:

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

Dați fiecărui submeniu un `id`: așa îl găsește Python (`main_menu.window`).
Elementele din File nu numesc încă nicio comandă, așa că apar gri: dați fiecăruia `command=` al unei comenzi pe care o
tratează aplicația dumneavoastră, așa cum face exemplul Python de mai jos.

## În Python

`MenuBar` și `SubMenu` au aceleași metode pentru construirea și modificarea meniurilor. Un punct de ancorare
(`before=`, `after=`) este o intrare, titlul ei în engleză fără tilde, sau o comandă.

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

Un element este activat cât timp ceva din aplicație îi poate rula comanda: un bloc `commands:` sau un handler
`on_<command>` pe widgetul care are focusul ori pe unul dintre părinții săi.

Intrările pot fi modificate în timp ce aplicația rulează:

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

## SubMenu, MenuItem și MenuLine

| Widget | Ce este | Liniile sale |
|---|---|---|
| `SubMenu` | O casetă de meniu, pe bară sau în interiorul altui meniu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` când o fereastră îl adaugă pe bară |
| `MenuItem` | O intrare care cere o comandă | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un separator | niciuna |

- Un element a cărui comandă nu o poate rula nimic în acest moment apare gri; un element fără `command` apare
  întotdeauna gri într-o bară de meniu (un [PopupMenu](popup-menu.md) îl răspunde în schimb).
- `key` se afișează doar cât timp niciun tabel de taste nu leagă comanda; o tastă legată se citește din atribuire.
- Un ✓ lângă un element este `checks()` al comenzii; `ticked: True` îl bifează oricum.

## Taste

| Tastă | Ce face |
|---|---|
| F10 | Deschide primul meniu |
| Alt+literă | Deschide meniul al cărui titlu marchează acea literă |
| Left, Right | Meniul vecin |
| Up, Down, Home, End | Mutare în meniul deschis |
| Enter, literă | Rulează elementul evidențiat sau pe cel marcat |
| Esc | Închide meniul |

## Vedeți și

- [`MenuBar` în referința bibliotecii](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
