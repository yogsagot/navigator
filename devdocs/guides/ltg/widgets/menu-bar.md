<!-- source: ca34f140d756 -->
# MenuBar

Izvieļņu rinda ekrana viersā: Turbo Vision `TMenuBar`. F10 voi Alt+burts nūlaiž izvieļni. Juos izvieļnis ir [SubMenu](#submenu-menuitem-i-menuline); kotrā ir īraksti, atdaleituoji i tuoļuokys apakšizvieļnis.

![Izvieļnis josla ar nūlaistu izvieļni File](../../en/widgets/shots/menu-bar.svg)

## Īzeimēšonā

Izvieļnis raksta kai kūku. Īrindys forma tur kotru īrokstu vīnā rindā:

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

Dūdit kotrai apakšizvieļnei `id`: piec tuo jū atrūn Python kods (`main_menu.window`). Izvieļnis File īraksti vēļ nanūsauc nivīnys komandys, tuodēļ jī ir palāki: dūdit kotram `command=` ar komandu, kū jūsu lītuotne apstruoduoj, kai tū dora Python pīmārs zemuok.

## Python kodā

`MenuBar` i `SubMenu` dola tuos pošys metodys izvieļņu taiseišonai i maiņai. Enkurs (`before=`, `after=`) ir īroksts, juo anglīšu paraksts bez tildem voi komanda.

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

Īroksts ir pīejams, cikom kas lītuotnē var izpildeit juo komandu: bloks `commands:` voi apstruoduotuojs `on_<command>` fokusā asūšajā lūgreikā voi kaidā juo vacuokā.

Īrokstus var maineit, kamēr lītuotne dorbojās:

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

| Lūgreiks | Kas tys ir | Juo rindys |
|---|---|---|
| `SubMenu` | Izvieļnis lūdzeņš, iz joslys voi cytys izvieļnis vydā | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, kod lūgs jū pīlik joslai |
| `MenuItem` | Vīns īroksts, kas prosa komandu | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Atdaleituojs | navīnys |

- Īroksts, kura komandu tagad nikas navar izpildeit, ir palāks; īroksts bez `command` izvieļnis joslā vysod ir palāks ([PopupMenu](popup-menu.md) tuo vītā atbiļd ar jū).
- `key` tiek ruodeits tikai, cikom nivīna taustenu tabula komandai napīsaista tausteņa; pīsaisteits tausteņs tiek nūlaseits nu pīsaistis.
- ✓ blokus īrokstam ir komandys `checks()`; `ticked: True` jū atzeimej naatkareigi nu tuo.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| F10 | Nūlaist pyrmū izvieļni |
| Alt+burts | Nūlaist izvieļni, kuras parakstā itys burts ir atzeimāts |
| Left, Right | Kaimiņu izvieļne |
| Up, Down, Home, End | Puorsavītuot attaiseitajā izvieļnē |
| Enter, burts | Izpildeit izgaismuotū voi atzeimātū īrokstu |
| Esc | Aiztaiseit izvieļni |

## Verīs ari

- [`MenuBar` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
