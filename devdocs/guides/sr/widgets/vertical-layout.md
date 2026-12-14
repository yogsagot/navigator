<!-- source: 61af99a2ba22 -->
# VerticalLayout

Деца једно испод другог, одозго надоле, свако широко колико и распоред. Распоред сам израчунава висину сваког
детета, па његова деца не примају `y`, `height` ни `anchors`: свако тражи простор наговештајима стила `basis` и
`grow`. Распоред сам ништа не исцртава.

![Колона редова за унос са натписима и ред дугмади у дну](../../en/widgets/shots/vertical-layout.svg)

## У означавању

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

Свако дете има сталну основу и `grow: 0`, осим празног натписа, који узима остатак: учините дијалог вишим и дугмад
остају у дну. Распоред унутар распореда је начин на који се оквир гради од редова и колона.

## У Python-у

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

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `spacing` | `0` | Празни редови између два видљива детета. |
| `justify` | `"start"` | `start`, `center` или `end`: где стоје деца када ниједно не расте и не испуњавају колону. |

Свако дете носи два наговештаја стила, које распоред чита:

| Наговештај | Подразумевано | Шта је |
|---|---|---|
| `basis` | `0` | Редови које дете тражи, додељени први, редом. |
| `grow` | `1` | Његова тежина у ономе што остане када се додели свака основа; `0` га задржава на основи. |

Скривено дете не добија ни простор ни размак, па скривање детета затвара празнину. Дете коме не остане ниједан ред
своди се на нула редова уместо да сабија она испред себе.

## Видети такође

- [`VerticalLayout` у референтном приручнику библиотеке](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md#распореди)
