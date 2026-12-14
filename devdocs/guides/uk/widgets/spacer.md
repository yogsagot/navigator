<!-- source: 150e2eb92d86 -->
# Spacer

Порожнє місце: віджет, що заповнює свою ділянку своїм тлом і нічим більше. У компонуванні він забирає простір, що
лишився, розсуваючи сусідів. Тут він тримає *Help* ліворуч у ряду кнопок, а *OK* і *Cancel* -- праворуч.

![Діалог, кнопки якого стоять окремо: Help ліворуч, OK і Cancel праворуч](../../en/widgets/shots/spacer.svg)

## У розмітці

Кнопки запитують свою ширину (`basis`) і жодної частки решти (`grow: 0`); заповнювач нічого не каже, тож він
розтягується.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## У Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Властивості

Власних немає. Він малюється тлом свого обчисленого стилю, тож його може розфарбувати правило таблиці стилів або
`inline_style`; у компонуванні він приймає підказки `basis` і `grow`, як будь-який дочірній віджет (`grow` дорівнює
1, якщо не вказано інше).

`Spacer` написано лише на Python: звичайний підклас `Widget` із `render`, без половини на розмітці. Це найменший
приклад компонента, який є лише кодом Python.

## Див. також

- [`Spacer` у довіднику бібліотеки](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненти](../08-components.md)
