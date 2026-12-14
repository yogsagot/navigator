<!-- source: ae6b7e0dd26f -->
# ButtonRow

En dialogrutas egen rad av knappar: alla knappar lika breda, två celler isär, centrerade. En [HorizontalLayout](horizontal-layout.md)
som placerar de knappar som en dialogruta annars skulle placera för hand.

![En dialogruta med en egen rad av tre knappar: Replace, Skip och Cancel](../../en/widgets/shots/button-row.svg)

## I märkspråket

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

`buttons: "none"` tar bort dialogrutans egna OK och Cancel; `buttons_row` listar de här i stället, så att de kommer
sist i tabbordningen som dialogrutans egna skulle ha gjort.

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

| Egenskap | Standard | Vad det är |
|---|---|---|
| `button_width` | `11` | Cellerna varje knapp får (nio för knappytan och markörerna, en för skuggan, en för luft); `0` ger varje knapp storlek efter dess rubrik. |
| `spacing` | `2` | Cellerna mellan två knappar. |
| `justify` | `"center"` | Var raden står; inget växer, så knapparna förblir centrerade. |

Raden är två rader hög om den inte säger något annat. Ett barns egen `basis` (och `grow`) i dess `style:` går före
`button_width`, och en dold knapp lämnar ifrån sig sin plats så att resten förblir centrerade.

## Se även

- [`ButtonRow` i biblioteksreferensen](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
