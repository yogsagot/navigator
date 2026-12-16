<!-- source: ae6b7e0dd26f -->
# ButtonRow

Երկխոսության պատուհանի սեփական կոճակների շարքը. բոլոր կոճակները նույն լայնության են, իրարից երկու վանդակ հեռու, կենտրոնում։ Սա [HorizontalLayout](horizontal-layout.md) է, որը դասավորում է այն կոճակները, որոնք երկխոսության պատուհանն այլապես ձեռքով կտեղադրեր։

![Երկխոսության պատուհան՝ երեք կոճակի սեփական շարքով. Replace, Skip և Cancel](../../en/widgets/shots/button-row.svg)

## Նշագրման մեջ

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

`buttons: "none"` տողը հանում է երկխոսության պատուհանի սեփական OK և Cancel կոճակները, իսկ `buttons_row`-ը դրանց փոխարեն թվարկում է այս կոճակները, որպեսզի դրանք անցման կարգում (Tab-ով) լինեն վերջինը, ինչպես կլինեին պատուհանի սեփականները։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `button_width` | `11` | Յուրաքանչյուր կոճակին հատկացված վանդակները (ինը՝ դեմքի և նշիչների, մեկը՝ ստվերի, մեկը՝ ազատ տարածքի). `0`-ի դեպքում յուրաքանչյուրի չափը որոշում է իր մակագրությունը։ |
| `spacing` | `2` | Երկու կոճակների միջև վանդակները։ |
| `justify` | `"center"` | Որտեղ է կանգնած շարքը. ոչինչ չի ձգվում, ուստի կոճակները մնում են կենտրոնում։ |

Շարքը երկու տող բարձրություն ունի, եթե այլ բան նշված չէ։ Զավակի սեփական `basis`-ը (և `grow`-ը) իր `style:` բլոկում գերակայում է `button_width`-ի նկատմամբ, իսկ թաքցված կոճակը զիջում է իր տեղը, որպեսզի մնացածները մնան կենտրոնում։

## Տե՛ս նաև

- [`ButtonRow` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
