<!-- source: 150e2eb92d86 -->
# Spacer

Пустое место: виджет, который заполняет свою область своим фоном и больше ничем. В компоновке он занимает оставшееся
пространство и раздвигает соседей. Здесь он держит *Помощь* слева в ряду кнопок, а *OK* и *Отмена* -- справа.

![Диалог, кнопки которого стоят порознь: Помощь слева, OK и Отмена справа](../../en/widgets/shots/spacer.svg)

## В разметке

Кнопки запрашивают свою ширину (`basis`) и никакой доли остатка (`grow: 0`); распорка ничего не указывает, поэтому
растягивается.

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

## На Python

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

## Свойства

Собственных нет. Он рисуется фоном своего вычисленного стиля, поэтому его можно раскрасить правилом таблицы стилей
или через `inline_style`; в компоновке он принимает подсказки `basis` и `grow`, как любой дочерний элемент (`grow`
равно 1, если не указано иное).

`Spacer` написан только на Python: обычный подкласс `Widget` с `render`, без половины на разметке. Это самый
маленький пример компонента, который состоит только из Python.

## См. также

- [`Spacer` в справочнике по библиотеке](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Компоненты](../08-components.md)
