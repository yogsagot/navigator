<!-- source: ca34f140d756 -->
# MenuBar

Rækken af menuer langs skærmens top: Turbo Visions `TMenuBar`. F10 eller Alt+bogstav folder en menu ud. Dens menuer
er [SubMenus](#submenu-menuitem-og-menuline); hver indeholder punkter, skillelinjer og yderligere undermenuer.

![En menulinje med sin File-menu foldet ud](../../en/widgets/shots/menu-bar.svg)

## I markup

Menuer skrives som et træ. Den indlejrede form holder hver post på én linje:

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

Giv hver undermenu et `id`: det er sådan, Python finder den (`main_menu.window`).
File-punkterne angiver endnu ingen kommando, så de vises grå: giv hvert af dem `command=` for en kommando, som dit
program håndterer, som Python-eksemplet nedenfor gør.

## I Python

`MenuBar` og `SubMenu` deler de samme metoder til at bygge og ændre menuer. Et anker (`before=`, `after=`) er en
post, dens engelske tekst uden tilder eller en kommando.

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

Et punkt er aktiveret, så længe noget i programmet kan køre dets kommando: en `commands:`-blok eller en
`on_<command>`-handler på den widget, der har fokus, eller en af dens forældre.

Posterne kan ændres, mens programmet kører:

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

## SubMenu, MenuItem og MenuLine

| Widget | Hvad den er | Dens linjer |
|---|---|---|
| `SubMenu` | En menuboks, på linjen eller inde i en anden menu | `text`, `id`, `tooltip`, `help_topic`; `after`/`before`, når et vindue føjer den til linjen |
| `MenuItem` | Én post, der beder om en kommando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | En skillelinje | ingen |

- Et punkt, hvis kommando intet kan køre lige nu, er gråt; et punkt uden `command` er altid gråt i en menulinje (en
  [PopupMenu](popup-menu.md) svarer i stedet med det).
- `key` vises kun, så længe ingen tastetabel binder kommandoen; en bundet tast læses af bindingen.
- Et ✓ ved et punkt er kommandoens `checks()`; `ticked: True` sætter flueben uanset hvad.

## Taster

| Tast | Hvad den gør |
|---|---|
| F10 | Fold den første menu ud |
| Alt+bogstav | Fold den menu ud, hvis tekst markerer det bogstav |
| Left, Right | Nabomenuen |
| Up, Down, Home, End | Flyt i den åbne menu |
| Enter, bogstav | Kør det fremhævede eller det markerede punkt |
| Esc | Luk menuen |

## Se også

- [`MenuBar` i biblioteksreferencen](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
