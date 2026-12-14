<!-- source: ca34f140d756 -->
# MenuBar

La fila de menús a la part superior de la pantalla: el `TMenuBar` de Turbo Vision. F10 o Alt+lletra despleguen un
menú. Els seus menús són [SubMenus](#submenu-menuitem-i-menuline); cadascun conté entrades, separadors i més
submenús.

![Una barra de menús amb el seu menú File desplegat](../../en/widgets/shots/menu-bar.svg)

## En marcatge

Els menús s'escriuen com un arbre. La forma en línia manté cada entrada en una sola línia:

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

Doneu un `id` a cada submenú: és com Python el troba (`main_menu.window`).
Les entrades de File encara no indiquen cap ordre, de manera que es mostren en gris: doneu a cadascuna el `command=`
d'una ordre que la vostra aplicació gestioni, com fa l'exemple en Python de més avall.

## En Python

`MenuBar` i `SubMenu` comparteixen els mateixos mètodes per construir i canviar menús. Un punt d'ancoratge (`before=`,
`after=`) és una entrada, el seu rètol anglès sense titlles, o una ordre.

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

Una entrada està activada mentre alguna cosa de l'aplicació pugui executar la seva ordre: un bloc `commands:`, o un
gestor `on_<command>` al giny amb el focus o a un dels seus pares.

Les entrades es poden canviar mentre l'aplicació s'executa:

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

| Giny | Què és | Les seves línies |
|---|---|---|
| `SubMenu` | Un quadre de menú, a la barra o dins d'un altre menú | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` quan una finestra l'afegeix a la barra |
| `MenuItem` | Una entrada que demana una ordre | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un separador | cap |

- Una entrada l'ordre de la qual ara mateix res no pot executar es mostra en gris; una entrada sense `command` sempre
  es mostra en gris en una barra de menús (un [PopupMenu](popup-menu.md) la respon en canvi).
- `key` només es mostra mentre cap taula de tecles no assigna l'ordre; una tecla assignada es llegeix de l'assignació.
- Una ✓ al costat d'una entrada és el `checks()` de l'ordre; `ticked: True` la marca igualment.

## Tecles

| Tecla | Què fa |
|---|---|
| F10 | Desplega el primer menú |
| Alt+lletra | Desplega el menú el rètol del qual marca aquesta lletra |
| Left, Right | El menú del costat |
| Up, Down, Home, End | Es mou pel menú obert |
| Enter, lletra | Executa l'entrada ressaltada, o la marcada |
| Esc | Tanca el menú |

## Vegeu també

- [`MenuBar` a la referència de la biblioteca](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Finestres i menús](../10-windows-and-menus.md)
