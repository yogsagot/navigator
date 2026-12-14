<!-- source: 61af99a2ba22 -->
# VerticalLayout

Bola vidjetlar birining ostida biri, yuqoridan pastga, har biri joylashuv kengligida. Joylashuv har bir bola
vidjetning balandligini oʻzi hisoblaydi, shuning uchun uning bola vidjetlari `y`, `height` yoki `anchors` olmaydi:
har biri joyni `basis` va `grow` uslub maslahatlari bilan soʻraydi. Joylashuv oʻzi hech narsa chizmaydi.

![Yorliqli kiritish satrlari ustuni, uning pastida tugmalar qatori](../../en/widgets/shots/vertical-layout.svg)

## Belgilashda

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

Boʻsh yorliqdan tashqari har bir bola vidjetda qatʼiy basis va `grow: 0` bor, boʻsh yorliq esa qolgan joyni oladi:
muloqot oynasini balandroq qiling, tugmalar pastda qoladi. Joylashuv ichidagi joylashuv qutini qatorlar va
ustunlardan qurish usulidir.

## Python da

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `spacing` | `0` | Ikki koʻrinadigan bola vidjet orasidagi boʻsh qatorlar. |
| `justify` | `"start"` | `start`, `center` yoki `end`: hech biri kattalashmasa va ular ustunni toʻldirmasa, bola vidjetlar qayerda turadi. |

Har bir bola vidjet joylashuv oʻqiydigan ikkita uslub maslahatini olib yuradi:

| Maslahat | Standart | Nima u |
|---|---|---|
| `basis` | `0` | Bola vidjet soʻraydigan qatorlar, birinchi navbatda, tartib boʻyicha beriladi. |
| `grow` | `1` | Har bir basis berilgandan keyin qolgan joydagi uning ulushi; `0` uni basis da ushlab turadi. |

Yashirin bola vidjet joy ham, oraliq ham olmaydi, shuning uchun uni yashirish boʻshliqni yopadi. Qatorsiz qolgan bola
vidjet oʻzidan oldingilarini siqib qoʻyish oʻrniga nolga qisqartiriladi.

## Shuningdek qarang

- [`VerticalLayout` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md#joylashuvlar)
