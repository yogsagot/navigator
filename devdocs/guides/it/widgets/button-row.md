<!-- source: ae6b7e0dd26f -->
# ButtonRow

La fila di pulsanti propria di una finestra di dialogo: tutti i pulsanti della stessa larghezza, a due celle di
distanza, centrati. Un [HorizontalLayout](horizontal-layout.md) che posiziona i pulsanti che una finestra di dialogo
altrimenti posizionerebbe a mano.

![Una finestra di dialogo con la propria fila di tre pulsanti: Replace, Skip e Cancel](../../en/widgets/shots/button-row.svg)

## Nel markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` toglie i pulsanti OK e Annulla propri della finestra di dialogo; `buttons_row` elenca invece questi,
così vengono per ultimi nell'ordine di tabulazione come farebbero quelli propri della finestra di dialogo.

## In Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `button_width` | `11` | Le celle che riceve ogni pulsante (nove di faccia e segni, una di ombra, una di aria); `0` dimensiona ciascuno in base alla sua didascalia. |
| `spacing` | `2` | Le celle tra due pulsanti. |
| `justify` | `"center"` | Dove si colloca la fila; nulla si allarga, quindi i pulsanti restano centrati. |

La fila è alta due righe se non dice altrimenti. I `basis` (e `grow`) propri di un figlio nel suo `style:` prevalgono
su `button_width`, e un pulsante nascosto cede il suo posto perché gli altri restino centrati.

## Vedi anche

- [`ButtonRow` nel riferimento della libreria](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
