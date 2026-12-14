<!-- source: ca34f140d756 -->
# MenuBar

La fila de menús a lo largo de la parte superior de la pantalla: el `TMenuBar` de Turbo Vision. F10 o Alt+letra
despliega un menú. Sus menús son [SubMenus](#submenu-menuitem-y-menuline); cada uno contiene elementos,
separadores y otros submenús.

![Una barra de menús con su menú File desplegado](../../en/widgets/shots/menu-bar.svg)

## En el marcado

Los menús se escriben como un árbol. La forma en línea mantiene cada entrada en una sola línea:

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

Dé un `id` a cada submenú: es como Python lo encuentra (`main_menu.window`).
Los elementos de File aún no nombran ningún comando, así que se muestran en gris: dé a cada uno el `command=` de uno
que su aplicación atienda, como hace el ejemplo de Python de abajo.

## En Python

`MenuBar` y `SubMenu` comparten los mismos métodos para construir y modificar menús. Un ancla (`before=`, `after=`)
es una entrada, su rótulo en inglés sin las marcas `~`, o un comando.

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

Un elemento está activado mientras algo en la aplicación pueda ejecutar su comando: un bloque `commands:`, o un
manejador `on_<command>` en el widget con el foco o en uno de sus padres.

Las entradas se pueden cambiar mientras la aplicación se ejecuta:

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

## SubMenu, MenuItem y MenuLine

| Widget | Qué es | Sus líneas |
|---|---|---|
| `SubMenu` | Un cuadro de menú, en la barra o dentro de otro menú | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` cuando una ventana lo añade a la barra |
| `MenuItem` | Una entrada que pide un comando | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un separador | ninguna |

- Un elemento cuyo comando nada puede ejecutar en este momento aparece en gris; un elemento sin `command` aparece
  siempre en gris en una barra de menús (un [PopupMenu](popup-menu.md) lo responde en su lugar).
- `key` solo se muestra mientras ninguna tabla de teclas asigna el comando; una tecla asignada se lee de la
  asignación.
- Una ✓ junto a un elemento es el `checks()` del comando; `ticked: True` la marca en cualquier caso.

## Teclas

| Tecla | Qué hace |
|---|---|
| F10 | Despliega el primer menú |
| Alt+letra | Despliega el menú cuyo rótulo marca esa letra |
| Left, Right | El menú vecino |
| Up, Down, Home, End | Moverse en el menú abierto |
| Enter, letra | Ejecuta el elemento resaltado, o el marcado |
| Esc | Cierra el menú |

## Véase también

- [`MenuBar` en la referencia de la biblioteca](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ventanas y menús](../10-windows-and-menus.md)
