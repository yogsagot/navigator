<!-- source: 61af99a2ba22 -->
# VerticalLayout

Дъщерни уиджети един под друг, отгоре надолу, всеки с ширината на подредбата. Подредбата изчислява височината на всеки
дъщерен уиджет, така че те не приемат `y`, `height` или `anchors`: всеки иска място с подсказките за стила `basis` и
`grow`. Подредбата сама не рисува нищо.

![Колона от полета за въвеждане с надписи и ред бутони в долния ѝ край](../../en/widgets/shots/vertical-layout.svg)

## В маркирането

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

Всеки дъщерен уиджет има фиксирано искано място и `grow: 0`, освен празния надпис, който заема останалото: направете
диалоговия прозорец по-висок и бутоните остават долу. Подредба в подредба е начинът, по който кутия се изгражда от
редове и колони.

## В Python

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `spacing` | `0` | Празни редове между два видими дъщерни уиджета. |
| `justify` | `"start"` | `start`, `center` или `end`: къде стоят дъщерните уиджети, когато никой от тях не расте и не запълват колоната. |

Всеки дъщерен уиджет носи две подсказки за стила, които подредбата чете:

| Подсказка | По подразбиране | Какво е |
|---|---|---|
| `basis` | `0` | Редовете, които уиджетът иска, отпуснати първи, по ред. |
| `grow` | `1` | Теглото му в това, което остава, след като всеки е получил исканото; `0` го оставя на исканото. |

Скрит дъщерен уиджет не получава нито място, нито разстояние, така че скриването му затваря празнината. Дъщерен
уиджет, за който не са останали редове, се свива до нула, вместо да притиска предишните.

## Вижте също

- [`VerticalLayout` в справочника на библиотеката](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md#подредби)
