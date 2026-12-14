<!-- source: ae6b7e0dd26f -->
# ButtonRow

En dialogboks' egen række knapper: alle knapper lige brede, to celler fra hinanden, centreret. Et
[HorizontalLayout](horizontal-layout.md), der placerer de knapper, en dialogboks ellers ville placere i hånden.

![En dialogboks med sin egen række af tre knapper: Replace, Skip og Cancel](../../en/widgets/shots/button-row.svg)

## I markup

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

`buttons: "none"` fjerner dialogboksens egne OK og Cancel; `buttons_row` angiver i stedet disse, så de kommer sidst i
tab-rækkefølgen, som dialogboksens egne ville.

## I Python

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `button_width` | `11` | De celler, hver knap får (ni til flade og markører, én til skygge, én til luft); `0` giver hver knap størrelse efter dens tekst. |
| `spacing` | `2` | Cellerne mellem to knapper. |
| `justify` | `"center"` | Hvor rækken står; intet vokser, så knapperne forbliver centreret. |

Rækken er to rækker høj, medmindre den siger andet. Et barns egen `basis` (og `grow`) i dets `style:` vinder over
`button_width`, og en skjult knap opgiver sin plads, så resten forbliver centreret.

## Se også

- [`ButtonRow` i biblioteksreferencen](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
