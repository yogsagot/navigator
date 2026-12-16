<!-- source: 61af99a2ba22 -->
# VerticalLayout

Деца едно под друго, од горе надолу, секое широко колку распоредот. Распоредот ја пресметува висината на секое дете,
па неговите деца не земаат `y`, `height` ниту `anchors`: секое бара простор со стилските совети `basis` и `grow`.
Распоредот сам не исцртува ништо.

![Колона линии за внес со ознаки и ред копчиња на нејзиното дно](../../en/widgets/shots/vertical-layout.svg)

## Во јазикот за означување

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

Секое дете има фиксен `basis` и `grow: 0`, освен празната ознака, што го зема она што останува: направете го
дијалогот повисок и копчињата остануваат на дното. Распоред во распоред е начинот на кој кутијата се гради од редови и
колони.

## Во Python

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

| Својство | Основно | Што е |
|---|---|---|
| `spacing` | `0` | Празни редови меѓу две видливи деца. |
| `justify` | `"start"` | `start`, `center` или `end`: каде стојат децата кога ниедно не расте и не ја пополнуваат колоната. |

Секое дете носи два стилски совети, што ги чита распоредот:

| Совет | Основно | Што е |
|---|---|---|
| `basis` | `0` | Редовите што ги бара детето, доделени први, по ред. |
| `grow` | `1` | Неговата тежина во она што останува откако ќе се доделат сите `basis`; `0` го задржува на неговиот `basis`. |

Скриено дете не добива простор ниту растојание, па криењето на едно го затвора празниот простор. Дете на кое не му
останал ниеден ред се скратува на нула наместо да ги стиска оние пред него.

## Видете исто така

- [`VerticalLayout` во референцата за библиотеката](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md#распореди)
