<!-- source: 61af99a2ba22 -->
# VerticalLayout

Дочерние элементы один под другим, сверху вниз, каждый шириной с компоновку. Компоновка сама вычисляет высоту каждого
дочернего элемента, поэтому они не принимают `y`, `height` или `anchors`: каждый просит место подсказками стиля `basis`
и `grow`. Сама компоновка ничего не рисует.

![Столбец строк ввода с метками и ряд кнопок внизу](../../en/widgets/shots/vertical-layout.svg)

## В разметке

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

У каждого дочернего элемента фиксированный размер и `grow: 0`, кроме пустой метки, которая забирает оставшееся:
сделайте диалог выше, и кнопки останутся внизу. Компоновка внутри компоновки — способ построить окно из строк и
столбцов.

## На Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `spacing` | `0` | Пустые строки между двумя видимыми дочерними элементами. |
| `justify` | `"start"` | `start`, `center` или `end`: где стоят дочерние элементы, когда ни один не растёт и они не заполняют столбец. |

Каждый дочерний элемент несёт две подсказки стиля, которые читает компоновка:

| Подсказка | По умолчанию | Что это |
|---|---|---|
| `basis` | `0` | Строки, которые просит дочерний элемент; выделяются первыми, по порядку. |
| `grow` | `1` | Его вес в том, что остаётся после того как выделены все запрошенные строки; `0` оставляет его при запрошенном размере. |

Скрытый дочерний элемент не получает ни места, ни промежутка, так что скрытие элемента закрывает зазор. Дочерний
элемент, которому не осталось строк, сжимается до нуля, а не теснит предыдущие.

## См. также

- [`VerticalLayout` в справочнике по библиотеке](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md#компоновки)
