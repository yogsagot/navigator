<!-- source: 61af99a2ba22 -->
# VerticalLayout

Bārni cyts zam cyta, nu viersa da zamaškai, kotrs tik plots kai izkuortuojums. Izkuortuojums aprēķinoj kotra bārna augstumu, tuo ka juo bārni napajem `y`, `height` voi `anchors`: kotrs prosa vītu ar stila mājīnim `basis` i `grow`. Izkuortuojums pats nikuo nazeimej.

![Stuobs ar īvodrindom ar parakstim i pogu rindu juo apakšā](../../en/widgets/shots/vertical-layout.svg)

## Īzeimēšonā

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

Kotram bārnam ir nūteikts `basis` i `grow: 0`, izjamūt tukšū parakstu, kurs aizjem atlykušū: padorit dialogu augstuoku, i pogys palīk apakšā. Izkuortuojums izkuortuojumā ir tys, kai nu rindu i stuobu sastuoda lūdzeni.

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `spacing` | `0` | Tukšys rindys storp diviem radzamim bārnim. |
| `justify` | `"start"` | `start`, `center` voi `end`: kur bārni nūsastuoj, kod nivīns nu jim naaug i jī naaizpylda stuoba. |

Kotram bārnam ir divi stila mājīni, kurus nūlasa izkuortuojums:

| Mājīņs | Nūklusiejums | Kas tys ir |
|---|---|---|
| `basis` | `0` | Rindys, kū bārns prosa, pīškiertys pyrmuos, piec kuorteibys. |
| `grow` | `1` | Juo svors tymā, kas palīk, kod vysi `basis` pīškierti; `0` jū patur juo `basis` lelumā. |

Slāptam bārnam natyk nikaidys vītys i nikaida atstarpis, tuo ka juo nūslēpšona aiztaisa spraugu. Bārns, kuram rindu napalics, teik sažņaugts da nulles, a naspīž īprīkš sevis esūšūs.

## Verīs ari

- [`VerticalLayout` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md#izkuortuojumi)
