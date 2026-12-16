<!-- source: ae6b7e0dd26f -->
# ButtonRow

Rêza bişkojkan a diyalogekê bi xwe: her bişkojk bi heman firehiyê, du xane ji hev dûr, li navendê. [HorizontalLayout](horizontal-layout.md)-ek e ku bişkojkên ku diyalogek wê wekî din bi destan bi cih bikira, bi cih dike.

![Diyalogek bi rêza xwe ya sê bişkojkan: Replace, Skip û Cancel](../../en/widgets/shots/button-row.svg)

## Di nîşankirinê de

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

`buttons: "none"` bişkojkên OK û Cancel ên diyalogê bi xwe radike; `buttons_row` li şûna wan van rêz dike, da ku ew di rêza Tab-ê de herî dawî bên, wek ên diyalogê bi xwe.

## Di Python-ê de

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

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `button_width` | `11` | Xaneyên ku her bişkojk distîne (neh ji bo rû û nîşanan, yek ji bo sîberê, yek ji bo valahiyê); `0` her yekê li gorî sernavê wê mezin dike. |
| `spacing` | `2` | Xaneyên di navbera du bişkojkan de. |
| `justify` | `"center"` | Rêz li ku radiweste; tiştek mezin nabe, ji ber vê yekê bişkojk li navendê dimînin. |

Heke rêz tiştekî din nebêje, du rêz bilind e. `basis` (û `grow`)-a zarokekê bi xwe di `style:`-a wê de li ser `button_width` bi ser dikeve, û bişkojkeke veşartî cihê xwe berdide da ku yên mayî li navendê bimînin.

## Binêre jî

- [`ButtonRow` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
