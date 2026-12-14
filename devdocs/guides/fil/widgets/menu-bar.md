<!-- source: ca34f140d756 -->
# MenuBar

Ang hilera ng mga menu sa itaas ng screen: ang `TMenuBar` ng Turbo Vision. Ibinababa ng F10 o Alt+titik ang isang
menu. Ang mga menu nito ay mga [SubMenu](#submenu-menuitem-at-menuline); may hawak ang bawat isa ng mga item,
separator at iba pang submenu.

![Isang menu bar na nakababa ang menu nitong File](../../en/widgets/shots/menu-bar.svg)

## Sa markup

Isinusulat ang mga menu bilang puno. Pinananatili ng inline na anyo ang bawat entry sa iisang linya:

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

Bigyan ng `id` ang bawat submenu: ito ang paraan ng Python para hanapin ito (`main_menu.window`).
Wala pang pinapangalanang utos ang mga item ng File, kaya kulay-abo ang mga ito: bigyan ang bawat isa ng `command=`
ng isang utos na hinahawakan ng iyong application, gaya ng ginagawa ng halimbawang Python sa ibaba.

## Sa Python

Pareho ang mga method ng `MenuBar` at `SubMenu` sa paggawa at pagbabago ng mga menu. Ang anchor (`before=`,
`after=`) ay isang entry, ang English na caption nito nang walang tilde, o isang utos.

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

Naka-enable ang isang item habang may bahagi ng application na kayang patakbuhin ang utos nito: isang block na
`commands:`, o isang handler na `on_<command>` sa naka-focus na widget o sa isa sa mga parent nito.

Mababago ang mga entry habang tumatakbo ang application:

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

## SubMenu, MenuItem at MenuLine

| Widget | Ano ito | Mga linya nito |
|---|---|---|
| `SubMenu` | Isang kahon ng menu, sa bar o sa loob ng ibang menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` kapag idinadagdag ito ng isang window sa bar |
| `MenuItem` | Isang entry na humihingi ng utos | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Isang separator | wala |

- Kulay-abo ang item na ang utos ay walang makapagpapatakbo sa ngayon; laging kulay-abo sa menu bar ang item na
  walang `command` (sinasagot ito ng [PopupMenu](popup-menu.md) sa halip).
- Ipinapakita lang ang `key` habang walang key table na nagba-bind ng utos; binabasa mula sa binding ang naka-bind
  na key.
- Ang ✓ sa tabi ng isang item ay ang `checks()` ng utos; minamarkahan ito ng `ticked: True` anuman ang mangyari.

## Mga key

| Key | Ginagawa nito |
|---|---|
| F10 | Ibaba ang unang menu |
| Alt+titik | Ibaba ang menu na ang caption ay nagmamarka ng titik na iyon |
| Left, Right | Ang katabing menu |
| Up, Down, Home, End | Gumalaw sa bukas na menu |
| Enter, titik | Patakbuhin ang naka-highlight, o ang minarkahang, item |
| Esc | Isara ang menu |

## Tingnan din

- [`MenuBar` sa sanggunian ng library](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Mga window at menu](../10-windows-and-menus.md)
