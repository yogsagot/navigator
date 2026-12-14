<!-- source: 61af99a2ba22 -->
# VerticalLayout

Figli uno sotto l'altro, dall'alto in basso, ciascuno largo quanto il layout. Il layout calcola l'altezza di ogni
figlio, quindi i suoi figli non prendono `y`, `height` né `anchors`: ciascuno chiede spazio con le indicazioni di
stile `basis` e `grow`. Un layout non disegna nulla da sé.

![Una colonna di righe di input con etichetta e una riga di pulsanti in fondo](../../en/widgets/shots/vertical-layout.svg)

## Nel markup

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

Ogni figlio ha una base fissa e `grow: 0` tranne l'etichetta vuota, che prende ciò che resta: rendi più alta la
finestra di dialogo e i pulsanti restano in fondo. Un layout dentro un layout è il modo in cui si costruisce un
riquadro con righe e colonne.

## In Python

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `spacing` | `0` | Righe vuote tra due figli visibili. |
| `justify` | `"start"` | `start`, `center` o `end`: dove stanno i figli quando nessuno di loro cresce e non riempiono la colonna. |

Ogni figlio porta due indicazioni di stile, lette dal layout:

| Indicazione | Predefinito | Che cos'è |
|---|---|---|
| `basis` | `0` | Le righe che il figlio chiede, concesse per prime, in ordine. |
| `grow` | `1` | Il suo peso in ciò che resta dopo aver concesso ogni base; `0` lo tiene alla sua base. |

Un figlio nascosto non riceve né spazio né spaziatura, quindi nasconderne uno chiude il vuoto. Un figlio rimasto
senza righe viene ridotto a zero invece di schiacciare quelli che lo precedono.

## Vedi anche

- [`VerticalLayout` nel riferimento della libreria](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md#layout)
