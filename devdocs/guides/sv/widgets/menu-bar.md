<!-- source: ca34f140d756 -->
# MenuBar

Raden med menyer längs skärmens överkant: Turbo Visions `TMenuBar`. F10 eller Alt+bokstav fäller ned en meny.
Dess menyer är [SubMenus](#submenu-menuitem-och-menuline); var och en håller menyalternativ, avgränsare och
ytterligare undermenyer.

![En menyrad med sin File-meny nedfälld](../../en/widgets/shots/menu-bar.svg)

## I märkspråket

Menyer skrivs som ett träd. Den inbäddade formen håller varje post på en rad:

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

Ge varje undermeny ett `id`: det är så Python hittar den (`main_menu.window`).
File-alternativen anger inget kommando ännu, så de visas gråade: ge vart och ett `command=` för ett kommando som ditt
program hanterar, som Python-exemplet nedan gör.

## I Python

`MenuBar` och `SubMenu` delar samma metoder för att bygga och ändra menyer. Ett ankare (`before=`, `after=`) är en
post, dess engelska rubrik utan tilde, eller ett kommando.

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

Ett menyalternativ är aktiverat medan något i programmet kan köra dess kommando: ett `commands:`-block, eller en
hanterare `on_<command>` på den widget som har fokus eller på någon av dess föräldrar.

Poster kan ändras medan programmet körs:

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

## SubMenu, MenuItem och MenuLine

| Widget | Vad det är | Dess rader |
|---|---|---|
| `SubMenu` | En menyruta, på menyraden eller inuti en annan meny | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` när ett fönster lägger till den på menyraden |
| `MenuItem` | En post som begär ett kommando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | En avgränsare | inga |

- Ett menyalternativ vars kommando ingenting kan köra just nu är gråat; ett alternativ utan `command` är alltid
  gråat på en menyrad (en [PopupMenu](popup-menu.md) svarar med det i stället).
- `key` visas bara medan ingen tangenttabell binder kommandot; en bunden tangent läses av från bindningen.
- En ✓ bredvid ett menyalternativ är kommandots `checks()`; `ticked: True` bockar för det oavsett.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| F10 | Fäll ned den första menyn |
| Alt+bokstav | Fäll ned den meny vars rubrik markerar den bokstaven |
| Left, Right | Grannmenyn |
| Up, Down, Home, End | Flytta i den öppna menyn |
| Enter, bokstav | Kör det markerade alternativet, eller det med den bokstaven |
| Esc | Stäng menyn |

## Se även

- [`MenuBar` i biblioteksreferensen](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fönster och menyer](../10-windows-and-menus.md)
