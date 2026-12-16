<!-- source: ca34f140d756 -->
# MenuBar

A fila de menús ao longo da parte superior da pantalla: o `TMenuBar` de Turbo Vision. F10 ou Alt+letra despregan un
menú. Os seus menús son [SubMenus](#submenu-menuitem-e-menuline); cada un contén entradas, separadores e outros
submenús.

![Unha barra de menú co seu menú File despregado](../../en/widgets/shots/menu-bar.svg)

## En marcado

Os menús escríbense como unha árbore. A forma en liña mantén cada entrada nunha soa liña:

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

Dea un `id` a cada submenú: é como o atopa Python (`main_menu.window`).
As entradas de File aínda non nomean ningunha orde, polo que se mostran en gris: dea a cada unha o `command=` dunha
orde que xestione a súa aplicación, como fai o exemplo en Python de máis abaixo.

## En Python

`MenuBar` e `SubMenu` comparten os mesmos métodos para construír e cambiar menús. Unha áncora (`before=`, `after=`)
é unha entrada, o seu rótulo en inglés sen tiles, ou unha orde.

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

Unha entrada está activada mentres algo na aplicación poida executar a súa orde: un bloque `commands:`, ou un
manexador `on_<command>` no widget co foco ou nun dos seus pais.

As entradas pódense cambiar mentres se executa a aplicación:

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

## SubMenu, MenuItem e MenuLine

| Widget | Que é | As súas liñas |
|---|---|---|
| `SubMenu` | Unha caixa do menú, na barra ou dentro doutro menú | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` cando unha xanela o engade á barra |
| `MenuItem` | Unha entrada que pide unha orde | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Un separador | ningunha |

- Unha entrada cuxa orde nada pode executar agora mesmo aparece en gris; unha entrada sen `command` está sempre en
  gris nunha barra de menú (un [PopupMenu](popup-menu.md) responde con ela no seu lugar).
- `key` só se mostra mentres ningunha táboa de teclas vincula a orde; unha tecla vinculada lese do atallo.
- Un ✓ xunto a unha entrada é o `checks()` da orde; `ticked: True` márcaa en calquera caso.

## Teclas

| Tecla | Que fai |
|---|---|
| F10 | Despregar o primeiro menú |
| Alt+letra | Despregar o menú cuxo rótulo marca esa letra |
| Left, Right | O menú veciño |
| Up, Down, Home, End | Moverse no menú aberto |
| Enter, letra | Executar a entrada resaltada, ou a marcada |
| Esc | Pechar o menú |

## Vexa tamén

- [`MenuBar` na referencia da biblioteca](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Xanelas e menús](../10-windows-and-menus.md)
