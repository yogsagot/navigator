<!-- source: 150e2eb92d86 -->
# Spacer

Spazio vuoto: un widget che riempie la sua area con il suo sfondo e nient'altro. In un layout prende lo spazio che
resta, allontanando i suoi vicini. Qui tiene *Help* a sinistra di una fila di pulsanti e *OK* e *Cancel* a destra.

![Una finestra di dialogo con i pulsanti separati: Help a sinistra, OK e Cancel a destra](../../en/widgets/shots/spacer.svg)

## Nel markup

I pulsanti chiedono la loro larghezza (`basis`) e nessuna parte del resto (`grow: 0`); lo spacer non dice nulla, quindi
si allarga.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## In Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Proprietà

Nessuna propria. Viene disegnato con lo sfondo del suo stile risolto, quindi una regola del foglio di stile o un
`inline_style` possono colorarlo; in un layout accetta le indicazioni `basis` e `grow` che accetta qualsiasi figlio
(`grow` vale 1 se non dice altrimenti).

`Spacer` è scritto solo in Python: una normale sottoclasse di `Widget` con un `render`, senza metà in markup. È
l'esempio più piccolo di un componente fatto solo di Python.

## Vedi anche

- [`Spacer` nel riferimento della libreria](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Componenti](../08-components.md)
