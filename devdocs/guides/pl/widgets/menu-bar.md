<!-- source: ca34f140d756 -->
# MenuBar

Rząd menu wzdłuż górnej krawędzi ekranu: `TMenuBar` z Turbo Vision. F10 albo Alt+litera rozwija menu. Jego menu to
[SubMenu](#submenu-menuitem-i-menuline); każde zawiera pozycje, separatory i kolejne podmenu.

![Pasek menu z rozwiniętym menu File](../../en/widgets/shots/menu-bar.svg)

## W znacznikach

Menu zapisuje się jako drzewo. Forma wbudowana mieści każdą pozycję w jednym wierszu:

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

Każdemu podmenu należy nadać `id`: po nim Python je znajduje (`main_menu.window`).
Pozycje menu File nie wskazują jeszcze żadnego polecenia, więc są wyszarzone: każdej należy dać `command=` takiego
polecenia, które aplikacja obsługuje, jak robi to poniższy przykład w Pythonie.

## W Pythonie

`MenuBar` i `SubMenu` mają te same metody do budowania i zmieniania menu. Punkt zaczepienia (`before=`, `after=`) to
pozycja, jej angielski podpis bez tyld albo polecenie.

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

Pozycja jest włączona, dopóki coś w aplikacji potrafi wykonać jej polecenie: blok `commands:` albo procedura obsługi
`on_<command>` na widżecie z fokusem lub jednym z jego rodziców.

Pozycje można zmieniać w czasie działania aplikacji:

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

## SubMenu, MenuItem i MenuLine

| Widżet | Co to jest | Jego wiersze |
|---|---|---|
| `SubMenu` | Okienko menu, na pasku albo wewnątrz innego menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, gdy okno dodaje je do paska |
| `MenuItem` | Jedna pozycja wywołująca polecenie | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Separator | brak |

- Pozycja, której polecenia nic w tej chwili nie potrafi wykonać, jest wyszarzona; pozycja bez `command` jest na
  pasku menu zawsze wyszarzona ([PopupMenu](popup-menu.md) natomiast na nią odpowiada).
- `key` jest pokazywany tylko wtedy, gdy żadna tablica klawiszy nie wiąże polecenia; powiązany klawisz jest odczytywany
  z wiązania.
- ✓ obok pozycji to `checks()` polecenia; `ticked: True` zaznacza ją niezależnie od tego.

## Klawisze

| Klawisz | Co robi |
|---|---|
| F10 | Rozwija pierwsze menu |
| Alt+litera | Rozwija menu, którego podpis wyróżnia tę literę |
| Left, Right | Sąsiednie menu |
| Up, Down, Home, End | Ruch w otwartym menu |
| Enter, litera | Wykonuje podświetloną albo oznaczoną pozycję |
| Esc | Zamyka menu |

## Zobacz też

- [`MenuBar` w dokumentacji biblioteki](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Okna i menu](../10-windows-and-menus.md)
