<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialogboksens egen rad med knapper: alle knappene like brede, to celler fra hverandre, sentrert. En
[HorizontalLayout](horizontal-layout.md) som plasserer knappene en dialogboks ellers ville plassert for hånd.

![En dialogboks med sin egen rad av tre knapper: Replace, Skip og Cancel](../../en/widgets/shots/button-row.svg)

## I markering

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

`buttons: "none"` fjerner dialogboksens egne OK og Cancel; `buttons_row` lister opp disse i stedet, så de kommer sist
i tabulatorrekkefølgen slik dialogboksens egne ville gjort.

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `button_width` | `11` | Cellene hver knapp får (ni til forside og markører, én til skygge, én til luft); `0` gir hver knapp størrelse etter teksten. |
| `spacing` | `2` | Cellene mellom to knapper. |
| `justify` | `"center"` | Hvor raden står; ingenting vokser, så knappene forblir sentrert. |

Raden er to rader høy med mindre den sier noe annet. Et barns egen `basis` (og `grow`) i `style:` vinner over
`button_width`, og en skjult knapp gir fra seg plassen sin så resten forblir sentrert.

## Se også

- [`ButtonRow` i bibliotekreferansen](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
