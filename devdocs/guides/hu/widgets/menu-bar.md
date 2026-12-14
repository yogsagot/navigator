<!-- source: ca34f140d756 -->
# MenuBar

A menük sora a képernyő tetején: a Turbo Vision `TMenuBar`-ja. Az F10 vagy az Alt+betű lenyit egy menüt. A menüi
[SubMenu-k](#submenu-menuitem-és-menuline); mindegyik menüpontokat, elválasztókat és további almenüket tartalmaz.

![Egy menüsor a File menüvel lenyitva](../../en/widgets/shots/menu-bar.svg)

## A jelölőnyelvben

A menüket faként kell leírni. A soron belüli forma minden bejegyzést egy sorban tart:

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

Adjon minden almenünek `id`-t: így találja meg a Python (`main_menu.window`).
A File menü pontjai még nem neveznek meg parancsot, ezért szürkén jelennek meg: adja meg mindegyiknek egy olyan
parancs `command=` értékét, amelyet az alkalmazása kezel, ahogyan az alábbi Python-példa teszi.

## Pythonban

A `MenuBar` és a `SubMenu` ugyanazokon a metódusokon osztozik a menük felépítéséhez és módosításához. Egy horgony
(`before=`, `after=`) lehet egy bejegyzés, annak tildék nélküli angol felirata, vagy egy parancs.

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

Egy menüpont addig engedélyezett, amíg az alkalmazásban valami le tudja futtatni a parancsát: egy `commands:`
blokk, vagy egy `on_<command>` kezelő a fókuszban lévő widgeten vagy annak valamelyik szülőjén.

A bejegyzések az alkalmazás futása közben is módosíthatók:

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

## SubMenu, MenuItem és MenuLine

| Widget | Mi ez | A sorai |
|---|---|---|
| `SubMenu` | Egy menüdoboz, a menüsoron vagy egy másik menün belül | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, amikor egy ablak adja hozzá a menüsorhoz |
| `MenuItem` | Egy bejegyzés, amely egy parancsot kér | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Egy elválasztó | nincs |

- Az a menüpont, amelynek parancsát éppen semmi sem tudja futtatni, szürke; a `command` nélküli menüpont egy
  menüsorban mindig szürke (egy [PopupMenu](popup-menu.md) ehelyett ő maga válaszol rá).
- A `key` csak addig látszik, amíg egyetlen billentyűtábla sem köti a parancsot; egy kötött billentyűt a
  hozzárendelésből olvas ki.
- A menüpont melletti ✓ a parancs `checks()` metódusa; a `ticked: True` ettől függetlenül bepipálja.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| F10 | Lenyitja az első menüt |
| Alt+betű | Lenyitja azt a menüt, amelynek felirata azt a betűt jelöli |
| Left, Right | A szomszédos menü |
| Up, Down, Home, End | Mozgás a nyitott menüben |
| Enter, betű | Futtatja a kiemelt, illetve a megjelölt menüpontot |
| Esc | Bezárja a menüt |

## Lásd még

- [`MenuBar` a könyvtári referenciában](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ablakok és menük](../10-windows-and-menus.md)
