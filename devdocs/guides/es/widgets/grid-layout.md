<!-- source: 579f523063ca -->
# GridLayout

Hijos en celdas iguales, con un número fijo de columnas de ancho, rellenadas fila a fila. No pinta nada por sí mismo:
solo coloca a sus hijos, así que aquí se muestra sosteniendo un teclado numérico de botones en un cuadro de diálogo.

![Un cuadro de diálogo con nueve botones en una cuadrícula de tres por tres](../../en/widgets/shots/grid-layout.svg)

## En el marcado

Los hijos no llevan `x`, `y` ni tamaño: la disposición da a cada uno una celda. La disposición misma se coloca como
cualquier otro hijo del cuadro de diálogo.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## En Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Un hijo añadido más tarde (`keys.add(...)`) u ocultado (`button.visible = False`) reorganiza el resto: un hijo oculto
no recibe celda.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `columns` | `1` | Cuántas celdas tiene una fila. Hay tantas filas como necesitan los hijos visibles. |
| `spacing` | `0` | Celdas vacías entre dos columnas y entre dos filas. |

Todas las columnas son igual de anchas y todas las filas igual de altas; las celdas que sobran de la división van a
las últimas columnas y filas. No hay celdas que abarquen varias ni tamaños por columna, y las indicaciones `basis` y
`grow` de los hijos se ignoran.

## Véase también

- [`GridLayout` en la referencia de la biblioteca](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md#disposiciones)
