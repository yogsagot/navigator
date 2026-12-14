<!-- source: ae6b7e0dd26f -->
# ButtonRow

Die eigene Schaltflächenreihe eines Dialogs: jede Schaltfläche gleich breit, zwei Zellen auseinander, zentriert. Ein
[HorizontalLayout](horizontal-layout.md), das die Schaltflächen platziert, die ein Dialog sonst von Hand platzieren
würde.

![Ein Dialog mit seiner eigenen Reihe aus drei Schaltflächen: Replace, Skip und Cancel](../../en/widgets/shots/button-row.svg)

## In Markup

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

`buttons: "none"` lässt OK und Abbrechen des Dialogs weg; `buttons_row` listet stattdessen diese auf, sodass sie
zuletzt in der Tab-Reihenfolge kommen, wie es die eigenen des Dialogs täten.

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `button_width` | `11` | Die Zellen, die jede Schaltfläche erhält (neun für Fläche und Markierungen, eine für den Schatten, eine Luft); `0` bemisst jede nach ihrer Beschriftung. |
| `spacing` | `2` | Die Zellen zwischen zwei Schaltflächen. |
| `justify` | `"center"` | Wo die Reihe steht; nichts wächst, also bleiben die Schaltflächen zentriert. |

Die Reihe ist zwei Zeilen hoch, sofern sie nichts anderes angibt. Ein eigenes `basis` (und `grow`) eines Kindes in
seinem `style:` hat Vorrang vor `button_width`, und eine versteckte Schaltfläche gibt ihren Platz ab, damit die
übrigen zentriert bleiben.

## Siehe auch

- [`ButtonRow` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
