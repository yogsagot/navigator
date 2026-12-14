<!-- source: 61af99a2ba22 -->
# VerticalLayout

Dzieci jedno pod drugim, od góry do dołu, każde tak szerokie jak układ. Układ wylicza wysokość każdego dziecka, więc
jego dzieci nie przyjmują `y`, `height` ani `anchors`: każde prosi o miejsce wskazówkami stylu `basis` i `grow`. Układ
sam niczego nie rysuje.

![Kolumna wierszy wprowadzania z etykietami i rzędem przycisków u dołu](../../en/widgets/shots/vertical-layout.svg)

## W znacznikach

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

Każde dziecko ma stałe `basis` i `grow: 0` poza pustą etykietą, która zajmuje to, co zostaje: po powiększeniu
wysokości okna dialogowego przyciski zostają u dołu. Układ wewnątrz układu to sposób na zbudowanie okna z wierszy i
kolumn.

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `spacing` | `0` | Puste wiersze między dwoma widocznymi dziećmi. |
| `justify` | `"start"` | `start`, `center` lub `end`: gdzie stoją dzieci, gdy żadne nie rośnie i nie wypełniają kolumny. |

Każde dziecko niesie dwie wskazówki stylu, odczytywane przez układ:

| Wskazówka | Domyślnie | Co to jest |
|---|---|---|
| `basis` | `0` | Wiersze, o które dziecko prosi, przyznawane najpierw, po kolei. |
| `grow` | `1` | Jego waga w tym, co zostaje po przyznaniu wszystkich `basis`; `0` zatrzymuje je przy jego `basis`. |

Ukryte dziecko nie dostaje miejsca ani odstępu, więc ukrycie go zamyka lukę. Dziecko, dla którego nie zostało ani
jednego wiersza, jest przycinane do zera, zamiast ściskać te przed nim.

## Zobacz też

- [`VerticalLayout` w dokumentacji biblioteki](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md#układy)
