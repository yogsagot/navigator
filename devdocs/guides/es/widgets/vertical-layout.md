<!-- source: 61af99a2ba22 -->
# VerticalLayout

Hijos uno debajo de otro, de arriba abajo, cada uno tan ancho como la disposición. La disposición calcula el alto de
cada hijo, así que sus hijos no llevan `y`, `height` ni `anchors`: cada uno pide espacio con las indicaciones de
estilo `basis` y `grow`. Una disposición no pinta nada por sí misma.

![Una columna de líneas de entrada con su etiqueta y una fila de botones al pie](../../en/widgets/shots/vertical-layout.svg)

## En el marcado

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Todos los hijos tienen una base fija y `grow: 0` salvo la etiqueta vacía, que ocupa lo que sobra: si se hace más alto
el cuadro de diálogo, los botones siguen al pie. Una disposición dentro de otra es la manera de construir un cuadro a
partir de filas y columnas.

## En Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `spacing` | `0` | Filas vacías entre dos hijos visibles. |
| `justify` | `"start"` | `start`, `center` o `end`: dónde quedan los hijos cuando ninguno crece y no llenan la columna. |

Cada hijo lleva dos indicaciones de estilo, que lee la disposición:

| Indicación | Predeterminado | Qué es |
|---|---|---|
| `basis` | `0` | Las filas que pide el hijo, concedidas primero, en orden. |
| `grow` | `1` | Su peso en lo que queda una vez concedidas todas las bases; `0` lo deja en su base. |

Un hijo oculto no recibe espacio ni separación, así que ocultar uno cierra el hueco. Un hijo que se queda sin filas se
reduce a ninguna en lugar de apretar a los anteriores.

## Véase también

- [`VerticalLayout` en la referencia de la biblioteca](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md#disposiciones)
