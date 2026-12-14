<!-- source: ae6b7e0dd26f -->
# ButtonRow

Диалог терезесінің өз батырмалар қатары: әр батырманың ені бірдей, араларында екі ұяшық, ортаға қойылған. Диалог
терезесі әйтпесе қолмен орналастыратын батырмаларды орналастыратын [HorizontalLayout](horizontal-layout.md).

![Өз үш батырмасынан тұратын қатары бар диалог терезесі: Replace, Skip және Cancel](../../en/widgets/shots/button-row.svg)

## Белгілеуде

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

`buttons: "none"` диалог терезесінің өз OK және Cancel батырмаларын алып тастайды; олардың орнына `buttons_row`
осыларды тізеді, сондықтан олар диалогтың өз батырмалары сияқты Tab ретінде соңында келеді.

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `button_width` | `11` | Әр батырмаға берілетін ұяшықтар (тоғызы бет пен белгілерге, біреуі көлеңкеге, біреуі бос орынға); `0` әр батырманың өлшемін оның жазуы бойынша анықтайды. |
| `spacing` | `2` | Екі батырманың арасындағы ұяшықтар. |
| `justify` | `"center"` | Қатардың тұратын орны; ештеңе созылмайды, сондықтан батырмалар ортада қалады. |

Өзгеше айтылмаса, қатардың биіктігі екі жол. Еншілес виджеттің `style:` ішіндегі өз `basis`-і (және `grow`-ы)
`button_width`-тен басым, ал жасырын батырма өз орнын босатады, сонда қалғандары ортада қалады.

## Сондай-ақ қараңыз

- [`ButtonRow` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
