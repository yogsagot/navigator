<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialog penjiresiniň öz düwmeler hatary: her düwmäniň ini birmeňzeş, aralarynda iki öýjük, hatar ortada. Dialog penjiresiniň başga ýagdaýda düwmelerini el bilen ýerleşdirjek işini edýän [HorizontalLayout](horizontal-layout.md).

![Öz üç düwmeli hatary bolan dialog penjiresi: Replace, Skip we Cancel](../../en/widgets/shots/button-row.svg)

## Belgilemede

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

`buttons: "none"` dialog penjiresiniň öz OK we Cancel düwmelerini aýyrýar; olaryň ýerine `buttons_row` şu düwmeleri sanaýar, şonuň üçin olar, dialog penjiresiniň öz düwmeleri ýaly, Tab tertibinde iň soňda gelýär.

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `button_width` | `11` | Her düwmä berilýän öýjükler (dokuzy ýüzi we belgileri üçin, biri kölegesi üçin, biri boşluk üçin); `0` her düwmäni ýazgysyna görä ölçeýär. |
| `spacing` | `2` | Iki düwmäniň arasyndaky öýjükler. |
| `justify` | `"center"` | Hataryň duran ýeri; hiç zat ulalmaýar, şonuň üçin düwmeler ortada galýar. |

Başgaça aýdylmasa, hatar iki setir beýiklikde bolýar. Çaganyň öz `style:` blokundaky `basis` (we `grow`) `button_width`-den üstün çykýar, gizlin düwme bolsa öz ýerini boşadýar, şeýlelikde galanlary ortada galýar.

## Şeýle hem serediň

- [`ButtonRow` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
