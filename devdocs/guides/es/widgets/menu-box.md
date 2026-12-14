<!-- source: ca7062c22550 -->
# MenuBox

Un menú abierto: una columna de entradas con marco, una de ellas seleccionada, pintada como la pinta
`TMenuBox.Draw` de Turbo Vision. Un [MenuBar](menu-bar.md) despliega uno bajo su rótulo y un
[PopupMenu](popup-menu.md) abre uno en cualquier sitio; un `MenuBox` es lo que pintan, y no atiende teclas propias.

![Un cuadro de menú titulado "Edit", con la segunda entrada seleccionada y una en gris](../../en/widgets/shots/menu-box.svg)

Una aplicación rara vez crea un cuadro por sí misma: escribe el [SubMenu](menu-bar.md#submenu-menuitem-y-menuline)
y deja que una barra o un menú emergente lo abra. Se crea uno directamente para pintar un menú que no recibe el
teclado, como una vista previa.

## En el marcado

Lo que muestra un cuadro son las entradas de un `SubMenu`; el cuadro mismo lo crea quien lo abre:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## En Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` es el `(width, height)` que ocupa un cuadro para *menu*: la entrada más ancha más seis, su
tecla y dos espacios, nunca menos de diez; una fila por entrada y dos para el marco. Un cuadro abierto más bajo que
eso se desplaza, con `▲` y `▼` en su marco donde hay entradas ocultas.

## Propiedades

| Nombre | Predeterminado | Qué es |
|---|---|---|
| `menu` | `None` | El `SubMenu` mostrado; el primer argumento del constructor. |
| `current` | `-1` | La entrada seleccionada, un índice en `entries()`; -1 para ninguna. |
| `title` | `""` | Un rótulo centrado en el marco superior; el cuadro se ensancha para contenerlo. |
| `footer` | `""` | Un rótulo centrado en el marco inferior. |
| `behind` | `None` | El widget desde cuyo punto de vista se decide qué entradas están activadas. |
| `shadow` | `True` | Proyecta la sombra de Turbo Vision. |

Una entrada aparece en gris cuando está `disabled` o nada puede ejecutar su comando desde `behind`; un conmutador
activado lleva la marca `√`. Sus partes para una hoja de estilos: `MenuBox::item` y `MenuBox::hotkey`, cada una con
`:selected` y `:disabled`.

## Teclas

Ninguna: la barra o el menú emergente que lo abrió mueve `current` y elige. `step(delta)`, `move(delta)` y
`page(delta)` son cómo lo mueven, saltándose los separadores.

## Véase también

- [`MenuBox` en la referencia de la biblioteca](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Ventanas y menús](../10-windows-and-menus.md)
