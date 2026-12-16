<!-- source: 61af99a2ba22 -->
# VerticalLayout

Fillos un debaixo do outro, de arriba abaixo, cada un tan ancho coma a disposición. A disposición calcula a altura de
cada fillo, así que os seus fillos non levan `y`, `height` nin `anchors`: cada un pide espazo coas indicacións de
estilo `basis` e `grow`. Unha disposición non pinta nada por si mesma.

![Unha columna de liñas de entrada con etiqueta e unha fila de botóns ao pé](../../en/widgets/shots/vertical-layout.svg)

## En marcado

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

Todos os fillos teñen unha base fixa e `grow: 0` agás a etiqueta baleira, que ocupa o que queda: faga a caixa de
diálogo máis alta e os botóns quedan ao pé. Unha disposición dentro doutra é como se constrúe unha caixa a partir de
filas e columnas.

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

| Propiedade | Por defecto | Que é |
|---|---|---|
| `spacing` | `0` | Filas baleiras entre dous fillos visibles. |
| `justify` | `"start"` | `start`, `center` ou `end`: onde se sitúan os fillos cando ningún medra e non enchen a columna. |

Cada fillo leva dúas indicacións de estilo, que le a disposición:

| Indicación | Por defecto | Que é |
|---|---|---|
| `basis` | `0` | As filas que pide o fillo, concedidas primeiro, en orde. |
| `grow` | `1` | O seu peso no que queda unha vez concedidas todas as bases; `0` deixao na súa base. |

Un fillo oculto non recibe espazo nin separación, así que ocultar un pecha o oco. Un fillo que queda sen filas
redúcese a ningunha en vez de apertar os anteriores.

## Vexa tamén

- [`VerticalLayout` na referencia da biblioteca](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md#disposicións)
