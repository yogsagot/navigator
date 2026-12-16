<!-- source: ca7062c22550 -->
# MenuBox

Un menú aberto: unha columna de entradas con marco, unha delas seleccionada, pintada como a pinta o `TMenuBox.Draw` de
Turbo Vision. Unha [MenuBar](menu-bar.md) desprega unha baixo o seu rótulo e un [PopupMenu](popup-menu.md) abre unha
en calquera lugar; un `MenuBox` é o que eles pintan, e non toma teclas propias.

![Unha caixa do menú titulada «Edit», coa segunda entrada seleccionada e unha en gris](../../en/widgets/shots/menu-box.svg)

Unha aplicación raramente crea unha caixa por si mesma: escribe o [SubMenu](menu-bar.md#submenu-menuitem-e-menuline)
e deixa que unha barra ou un menú emerxente o abra. Cree unha directamente para pintar un menú que non tome o teclado,
como unha vista previa.

## En marcado

O que mostra unha caixa son as entradas dun `SubMenu`; a caixa en si créaa quen a abre:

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

`MenuBox.measure(menu)` é o `(width, height)` que ocupa unha caixa para *menu*: a entrada máis ancha máis seis, a
súa tecla e dous espazos, nunca menos de dez; unha fila por entrada e dúas para o marco. Unha caixa aberta máis curta
ca iso desprázase, con `▲` e `▼` no seu marco onde hai entradas ocultas.

## Propiedades

| Nome | Por defecto | Que é |
|---|---|---|
| `menu` | `None` | O `SubMenu` que se mostra; o primeiro argumento do construtor. |
| `current` | `-1` | A entrada seleccionada, un índice en `entries()`; -1 para ningunha. |
| `title` | `""` | Un rótulo centrado no marco superior; a caixa ensánchase para contelo. |
| `footer` | `""` | Un rótulo centrado no marco inferior. |
| `behind` | `None` | O widget desde cuxo punto de vista se decide que entradas están activadas. |
| `shadow` | `True` | Proxecta a sombra de Turbo Vision. |

Unha entrada aparece en gris cando está `disabled` ou cando nada pode executar a súa orde desde `behind`; unha
alternancia activada márcase con `√`. As súas partes para unha folla de estilos: `MenuBox::item` e
`MenuBox::hotkey`, cada unha con `:selected` e `:disabled`.

## Teclas

Ningunha: a barra ou o menú emerxente que a abriu move `current` e escolle. `step(delta)`, `move(delta)` e
`page(delta)` son como a moven, saltando os separadores.

## Vexa tamén

- [`MenuBox` na referencia da biblioteca](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Xanelas e menús](../10-windows-and-menus.md)
