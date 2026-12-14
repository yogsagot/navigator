<!-- source: 61af99a2ba22 -->
# VerticalLayout

Otroci drug pod drugim, od zgoraj navzdol, vsak tako širok kot postavitev. Postavitev izračuna višino vsakega otroka,
zato njeni otroci ne dobijo `y`, `height` ali `anchors`: vsak zaprosi za prostor s slogovnima namigoma `basis` in
`grow`. Postavitev sama ne izriše ničesar.

![Stolpec vnosnih vrstic z napisi in vrsta gumbov ob njegovem dnu](../../en/widgets/shots/vertical-layout.svg)

## V oznakah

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

Vsak otrok ima stalno osnovo in `grow: 0`, razen praznega gradnika Label, ki vzame preostanek: povečajte višino pogovornega
okna in gumbi ostanejo na dnu. Postavitev v postavitvi je način, kako se polje sestavi iz vrstic in stolpcev.

## V Pythonu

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `spacing` | `0` | Prazne vrstice med dvema vidnima otrokoma. |
| `justify` | `"start"` | `start`, `center` ali `end`: kje stojijo otroci, kadar nobeden ne raste in ne zapolnijo stolpca. |

Vsak otrok nosi dva slogovna namiga, ki ju prebere postavitev:

| Namig za postavitev | Privzeto | Kaj je |
|---|---|---|
| `basis` | `0` | Vrstice, za katere otrok zaprosi; dodeljene so najprej, po vrsti. |
| `grow` | `1` | Njegova utež v tistem, kar ostane, ko so dodeljene vse osnove; `0` ga obdrži pri njegovi osnovi. |

Skrit otrok ne dobi ne prostora ne razmika, zato skritje otroka zapre vrzel. Otrok, ki mu ne ostane nobena vrstica,
se omeji na nič, namesto da bi stiskal tiste pred njim.

## Glejte tudi

- [`VerticalLayout` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md#postavitve)
