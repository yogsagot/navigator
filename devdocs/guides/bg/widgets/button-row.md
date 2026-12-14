<!-- source: ae6b7e0dd26f -->
# ButtonRow

Собственият ред бутони на диалоговия прозорец: всички бутони с една ширина, на две клетки един от друг, центрирани.
[HorizontalLayout](horizontal-layout.md), който поставя бутоните, които иначе диалоговият прозорец би поставил ръчно.

![Диалогов прозорец със собствен ред от три бутона: Replace, Skip и Cancel](../../en/widgets/shots/button-row.svg)

## В маркирането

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

`buttons: "none"` премахва собствените OK и Отказ на диалоговия прозорец; вместо тях `buttons_row` изброява тези,
така че те са последни в реда на Tab, както биха били собствените му.

## В Python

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

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `button_width` | `11` | Клетките, които получава всеки бутон (девет за лицето и маркерите, една за сянката, една за въздух); `0` оразмерява всеки според надписа му. |
| `spacing` | `2` | Клетките между два бутона. |
| `justify` | `"center"` | Къде стои редът; нищо не расте, така че бутоните остават центрирани. |

Редът е висок два реда, освен ако не е зададено друго. Собственият `basis` (и `grow`) на дъщерен уиджет в неговия
`style:` има предимство пред `button_width`, а скрит бутон отстъпва мястото си, така че останалите да са центрирани.

## Вижте също

- [`ButtonRow` в справочника на библиотеката](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
