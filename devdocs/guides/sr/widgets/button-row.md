<!-- source: ae6b7e0dd26f -->
# ButtonRow

Сопствени ред дугмади једног дијалога: сва дугмад исте ширине, на размаку од две ћелије, центрирана. То је
[HorizontalLayout](horizontal-layout.md) који распоређује дугмад која би дијалог иначе распоређивао ручно.

![Дијалог са сопственим редом од три дугмета: Replace, Skip и Cancel](../../en/widgets/shots/button-row.svg)

## У означавању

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

`buttons: "none"` уклања сопствена дугмад дијалога OK и Откажи; `buttons_row` уместо њих наводи ова, па она долазе
последња у редоследу Tab-а, као што би долазила сопствена дугмад дијалога.

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `button_width` | `11` | Ћелије које добија свако дугме (девет за лице и ознаке, једна за сенку, једна за размак); `0` одређује величину сваког према његовом натпису. |
| `spacing` | `2` | Ћелије између два дугмета. |
| `justify` | `"center"` | Где ред стоји; ништа не расте, па дугмад остају центрирана. |

Ред је висок два реда, осим ако није другачије наведено. Сопствени `basis` (и `grow`) детета у његовом блоку `style:`
има предност над `button_width`, а скривено дугме уступа своје место, па остала остају центрирана.

## Видети такође

- [`ButtonRow` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
