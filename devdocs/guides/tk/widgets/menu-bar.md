<!-- source: ca34f140d756 -->
# MenuBar

Ekranyň ýokarsy boýunça menýular hatary: Turbo Vision-yň `TMenuBar`-y. F10 ýa-da Alt+harp menýuny aşak açýar. Onuň
menýulary [SubMenu](#submenu-menuitem-we-menuline)-lardyr; her biri elementleri, aýyryjy çyzyklary we ýene kiçi
menýulary saklaýar.

![File menýusy aşak açylan menýu zolagy](../../en/widgets/shots/menu-bar.svg)

## Belgilemede

Menýular agaç görnüşinde ýazylýar. Setiriçi görnüş her elementi bir setirde saklaýar:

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

Her kiçi menýuda `id` bolmaly: Python ony şonuň bilen tapýar (`main_menu.window`). File elementleri entek hiç bir buýrugy
görkezmeýär, şonuň üçin çal görünýär: olaryň her birine programmaňyzyň işleýän buýrugynyň `command=`-ini beriň,
aşakdaky Python mysalynda edilişi ýaly.

## Python-da

`MenuBar` we `SubMenu` menýulary gurmak we üýtgetmek üçin şol bir metodlary paýlaşýar. Daýanç (`before=`, `after=`)
element, onuň tildesiz iňlisçe ýazgysy ýa-da buýruk bolup biler.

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

Element programmadaky bir zat onuň buýrugyny işledip bilýän wagty açykdyr: `commands:` blogy ýa-da fokusdaky
widjetde ýa-da onuň ene-atalarynyň birinde `on_<command>` işleýjisi.

Elementleri programma işläp durka üýtgedip bolýar:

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

## SubMenu, MenuItem we MenuLine

| Widjet | Näme | Onuň setirleri |
|---|---|---|
| `SubMenu` | Zolakdaky ýa-da başga menýunyň içindäki menýu gutusy | `text`, `id`, `tooltip`, `help_topic`; penjire ony zolaga goşanda `after`/`before` |
| `MenuItem` | Buýruk soraýan bir element | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Aýyryjy çyzyk | ýok |

- Häzir hiç zadyň işledip bilmeýän buýrugy bolan element çal bolýar; `command`-y bolmadyk element menýu zolagynda
  hemişe çal bolýar (onuň ýerine [PopupMenu](popup-menu.md) ony jogap hökmünde berýär).
- `key` diňe hiç bir düwme tablisasy buýrugy baglamaýan wagty görkezilýär; baglanan düwme baglamadan okalýar.
- Elementiň ýanyndaky ✓ buýrugyň `checks()`-idir; `ticked: True` ony islendik ýagdaýda belleýär.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| F10 | Birinji menýuny aşak açmak |
| Alt+harp | Ýazgysynda şol harp bellenen menýuny aşak açmak |
| Left, Right | Goňşy menýu |
| Up, Down, Home, End | Açyk menýuda hereket etmek |
| Enter, harp | Ýagtyldylan ýa-da bellenen elementi işletmek |
| Esc | Menýuny ýapmak |

## Şeýle hem serediň

- [`MenuBar` kitaphana salgylanmasynda](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
