<!-- source: 61af99a2ba22 -->
# VerticalLayout

Զավակները մեկը մյուսի տակ՝ վերևից ներքև, յուրաքանչյուրը դասավորության լայնությամբ։ Դասավորությունն ինքն է հաշվում յուրաքանչյուր զավակի բարձրությունը, ուստի նրա զավակները չեն ստանում `y`, `height` կամ `anchors`․ յուրաքանչյուրը տեղ է խնդրում `basis` և `grow` ոճի հուշումներով։ Դասավորությունն ինքը ոչինչ չի նկարում։

![Պիտակներով մուտքագրման տողերի սյունակ՝ ներքևում կոճակների շարքով](../../en/widgets/shots/vertical-layout.svg)

## Նշագրման մեջ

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

Յուրաքանչյուր զավակ ունի հաստատուն basis և `grow: 0`, բացի դատարկ պիտակից, որը վերցնում է մնացածը․ դարձրեք երկխոսության պատուհանն ավելի բարձր, և կոճակները կմնան ներքևում։ Դասավորությունը դասավորության մեջ՝ այսպես է տուփը կառուցվում շարքերից և սյունակներից։

## Python-ում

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

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `spacing` | `0` | Դատարկ շարքեր երկու տեսանելի զավակների միջև։ |
| `justify` | `"start"` | `start`, `center` կամ `end`՝ որտեղ են կանգնում զավակները, երբ նրանցից ոչ մեկը չի մեծանում, և նրանք չեն լցնում սյունակը։ |

Յուրաքանչյուր զավակ ունի երկու ոճի հուշում, որոնք կարդում է դասավորությունը․

| Հուշում | Լռելյայն | Ինչ է այն |
|---|---|---|
| `basis` | `0` | Շարքերը, որոնք խնդրում է զավակը, տրվում են առաջինը, ըստ հերթականության։ |
| `grow` | `1` | Նրա կշիռը այն բանում, ինչ մնում է բոլոր basis-ները տալուց հետո․ `0`-ն այն պահում է իր basis-ի չափով։ |

Թաքցված զավակը ոչ տեղ է ստանում, ոչ էլ միջակայք, ուստի այն թաքցնելը փակում է բացը։ Զավակը, որին շարք չի մնացել, սեղմվում է մինչև զրո, փոխանակ սեղմելու իրենից առաջ եկողներին։

## Տե՛ս նաև

- [`VerticalLayout` գրադարանի տեղեկատուում](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md#դասավորություններ)
