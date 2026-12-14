<!-- source: ca34f140d756 -->
# MenuBar

Raden med menyer øverst på skjermen: Turbo Visions `TMenuBar`. F10 eller Alt+bokstav trekker ned en meny.
Menyene er [SubMenu-er](#submenu-menuitem-og-menuline); hver inneholder menyvalg, skillelinjer og flere undermenyer.

![En menylinje med File-menyen trukket ned](../../en/widgets/shots/menu-bar.svg)

## I markering

Menyer skrives som et tre. Den innebygde formen holder hver oppføring på én linje:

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

Gi hver undermeny en `id`: det er slik Python finner den (`main_menu.window`).
Valgene i File-menyen angir ingen kommando ennå, så de vises grå: gi hvert av dem `command=` for en kommando programmet ditt håndterer, slik Python-eksemplet nedenfor gjør.

## I Python

`MenuBar` og `SubMenu` deler de samme metodene for å bygge og endre menyer. Et anker (`before=`, `after=`) er en oppføring, dens engelske tekst uten tilder, eller en kommando.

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

Et menyvalg er aktivert så lenge noe i programmet kan kjøre kommandoen: en `commands:`-blokk, eller en `on_<command>`-behandler på widgeten som har fokus eller en av foreldrene dens.

Oppføringer kan endres mens programmet kjører:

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

| Widget | Hva den er | Linjene dens |
|---|---|---|
| `SubMenu` | En menyboks, på linjen eller inne i en annen meny | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` når et vindu legger den til på linjen |
| `MenuItem` | Én oppføring som ber om en kommando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | En skillelinje | ingen |

- Et menyvalg med en kommando som ingenting kan kjøre akkurat nå, er grått; et menyvalg uten `command` er alltid grått i en menylinje (en [PopupMenu](popup-menu.md) besvarer det i stedet).
- `key` vises bare så lenge ingen tastetabell binder kommandoen; en bundet tast leses av bindingen.
- En ✓ ved et menyvalg er kommandoens `checks()`; `ticked: True` krysser det av uansett.

## Taster

| Tast | Hva den gjør |
|---|---|
| F10 | Trekk ned den første menyen |
| Alt+bokstav | Trekk ned menyen der teksten markerer den bokstaven |
| Left, Right | Nabomenyen |
| Up, Down, Home, End | Flytt i den åpne menyen |
| Enter, bokstav | Kjør det uthevede, eller det markerte, menyvalget |
| Esc | Lukk menyen |

## Se også

- [`MenuBar` i bibliotekreferansen](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
