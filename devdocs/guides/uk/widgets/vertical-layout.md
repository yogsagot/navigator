<!-- source: 61af99a2ba22 -->
# VerticalLayout

Дочірні елементи один під одним, згори донизу, кожен завширшки з компонування. Компонування саме обчислює висоту кожного дочірнього елемента, тож вони не задають ні `y`, ні `height`, ні `anchors`: кожен просить місце підказками стилю `basis` і `grow`. Компонування саме нічого не малює.

![Стовпчик рядків введення з мітками і ряд кнопок унизу](../../en/widgets/shots/vertical-layout.svg)

## У розмітці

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

Кожен дочірній елемент має фіксований базовий розмір і `grow: 0`, крім порожньої мітки, яка забирає залишок: зробіть діалог вищим — і кнопки лишаться внизу. Компонування всередині компонування — це спосіб зібрати вікно з рядків і стовпчиків.

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `spacing` | `0` | Порожні рядки між двома видимими дочірніми елементами. |
| `justify` | `"start"` | `start`, `center` або `end`: де стоять дочірні елементи, коли жоден із них не росте і вони не заповнюють стовпчик. |

Кожен дочірній елемент несе дві підказки стилю, які читає компонування:

| Підказка | Типово | Що це |
|---|---|---|
| `basis` | `0` | Рядки, які просить дочірній елемент; їх виділяють першими, по порядку. |
| `grow` | `1` | Його вага в тому, що лишається після виділення всіх базових розмірів; `0` залишає йому лише базовий розмір. |

Прихований дочірній елемент не отримує ні місця, ні проміжку, тож приховування закриває прогалину. Дочірній елемент, якому не лишилося рядків, обмежується нулем рядків, а не стискає попередні.

## Див. також

- [`VerticalLayout` у довіднику бібліотеки](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md#компонування)
