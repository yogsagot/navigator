<!-- source: ae6b7e0dd26f -->
# ButtonRow

Власний ряд кнопок діалогу: кожна кнопка однакової ширини, з проміжком у дві клітинки, ряд вирівняно по центру.
Це [HorizontalLayout](horizontal-layout.md), який розставляє кнопки, що їх діалог інакше розставляв би вручну.

![Діалог із власним рядом із трьох кнопок: Replace, Skip і Cancel](../../en/widgets/shots/button-row.svg)

## У розмітці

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

`buttons: "none"` прибирає власні кнопки OK і Cancel діалогу; `buttons_row` натомість перелічує ці кнопки, тож вони
стоять останніми в порядку переходу клавішею Tab, як стояли б власні кнопки діалогу.

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `button_width` | `11` | Скільки клітинок отримує кожна кнопка (дев'ять на лицьовий бік і маркери, одна на тінь, одна на проміжок); `0` визначає розмір кожної за її надписом. |
| `spacing` | `2` | Скільки клітинок між двома кнопками. |
| `justify` | `"center"` | Де стоїть ряд; ніщо не розтягується, тож кнопки лишаються по центру. |

Ряд має висоту два рядки, якщо не вказано інше. Власні `basis` (і `grow`) дочірнього віджета в його `style:`
переважають `button_width`, а прихована кнопка віддає своє місце, щоб решта лишалася по центру.

## Див. також

- [`ButtonRow` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
