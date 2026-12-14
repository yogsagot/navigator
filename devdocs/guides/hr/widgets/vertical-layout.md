<!-- source: 61af99a2ba22 -->
# VerticalLayout

Djeca jedno ispod drugoga, odozgo prema dolje, svako široko kao raspored. Raspored izračunava visinu svakog djeteta,
pa njegova djeca ne primaju `y`, `height` ni `anchors`: svako traži prostor stilskim naputcima `basis` i `grow`.
Raspored sam ništa ne iscrtava.

![Stupac redaka za unos s natpisima i redak gumba na dnu](../../en/widgets/shots/vertical-layout.svg)

## U označavanju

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

Svako dijete ima stalnu osnovicu i `grow: 0` osim praznog natpisa, koji uzima ostatak: povećajte visinu dijaloškog
okvira i gumbi ostaju na dnu. Raspored unutar rasporeda način je na koji se okvir gradi od redaka i stupaca.

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `spacing` | `0` | Prazni redci između dvoje vidljive djece. |
| `justify` | `"start"` | `start`, `center` ili `end`: gdje stoje djeca kad nijedno ne raste i ne ispunjavaju stupac. |

Svako dijete nosi dva stilska naputka, koja raspored čita:

| Naputak | Zadano | Što je |
|---|---|---|
| `basis` | `0` | Redci koje dijete traži, dodijeljeni prvi, redom. |
| `grow` | `1` | Njegova težina u onome što ostane kad se dodijele sve osnovice; `0` ga drži na njegovoj osnovici. |

Skriveno dijete ne dobiva ni prostor ni razmak, pa skrivanje jednoga zatvara prazninu. Dijete kojem nije ostao
nijedan redak svodi se na nula redaka umjesto da stisne ona prije njega.

## Vidi također

- [`VerticalLayout` u referentnom priručniku knjižnice](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md#rasporedi)
