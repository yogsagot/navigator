<!-- source: ca34f140d756 -->
# MenuBar

Pantailaren goialdean dagoen menu-errenkada: Turbo Vision-en `TMenuBar`. F10 teklak edo Alt+letrak menu bat zabaltzen
du. Bere menuak [SubMenu](#submenu-menuitem-eta-menuline) motakoak dira; bakoitzak sarrerak, bereizleak eta azpimenu
gehiago ditu.

![Menu-barra bat, File menua zabalduta duela](../../en/widgets/shots/menu-bar.svg)

## Markaketan

Menuak zuhaitz gisa idazten dira. Lerroko formak sarrera bakoitza lerro bakarrean mantentzen du:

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

Eman `id` bat azpimenu guztiei: horrela aurkitzen du Pythonek (`main_menu.window`).
File menuko sarrerek ez dute oraindik komandorik izendatzen, eta, beraz, grisez ageri dira: eman bakoitzari zure
aplikazioak kudeatzen duen komando baten `command=`, beheko Python adibideak egiten duen bezala.

## Pythonen

`MenuBar` eta `SubMenu` klaseek metodo berak partekatzen dituzte menuak eraiki eta aldatzeko. Aingura bat (`before=`,
`after=`) sarrera bat da, haren ingelesezko etiketa tilderik gabe, edo komando bat.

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

Sarrera bat gaituta dago aplikazioko zerbaitek bere komandoa exekuta dezakeen bitartean: `commands:` bloke batek, edo
fokua duen widgetaren edo haren gurasoetako baten `on_<command>` kudeatzaile batek.

Sarrerak aplikazioa martxan dagoen bitartean alda daitezke:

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

## SubMenu, MenuItem eta MenuLine

| Widgeta | Zer den | Bere lerroak |
|---|---|---|
| `SubMenu` | Menu-koadro bat, barran edo beste menu baten barruan | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` leiho batek barrari gehitzen dionean |
| `MenuItem` | Komando bat eskatzen duen sarrera bat | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Bereizle bat | bat ere ez |

- Une honetan ezerk exekuta ezin duen komandoa duen sarrera grisez ageri da; `command` gabeko sarrera bat beti
  ageri da grisez menu-barra batean ([PopupMenu](popup-menu.md) batek, aldiz, berak erantzuten dio).
- `key` tekla-taula batek komandoa lotzen ez duen bitartean baino ez da erakusten; lotutako tekla loturatik
  irakurtzen da.
- Sarrera baten ondoko ✓ komandoaren `checks()` da; `ticked: True` balioak edonola markatzen du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| F10 | Lehen menua zabaldu |
| Alt+letra | Etiketak letra hori markatzen duen menua zabaldu |
| Left, Right | Ondoko menua |
| Up, Down, Home, End | Mugitu irekitako menuan |
| Enter, letra | Exekutatu nabarmendutako sarrera, edo markatutakoa |
| Esc | Itxi menua |

## Ikusi hauek ere

- [`MenuBar` liburutegiaren erreferentzian](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
