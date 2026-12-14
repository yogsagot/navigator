<!-- source: c5561b764015 -->
# HorizontalLayout

Dzieci obok siebie, od lewej do prawej, każde tak wysokie jak układ. Układ wylicza szerokość każdego dziecka, więc
jego dzieci nie przyjmują `x`, `width` ani `anchors`: każde prosi o miejsce wskazówkami stylu `basis` i `grow`. Układ
sam niczego nie rysuje.

![Wiersz wyszukiwania: etykieta, wiersz wprowadzania zajmujący resztę i przycisk](../../en/widgets/shots/horizontal-layout.svg)

## W znacznikach

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Po rozciągnięciu okna dialogowego rośnie tylko wiersz wprowadzania. Dziecko, które nic nie mówi, ma `grow: 1` i dzieli
to, co zostaje, po równo z rodzeństwem. Reguła arkusza stylów mówi to od razu dla całej klasy:
`Dialog Button { basis: 10; grow: 0 }`.

Każde dziecko jest tak wysokie jak układ. Wiersz ma wysokość jeden, więc przycisk jest `flat`, bo cień przycisku
potrzebuje drugiego wiersza.

## W Pythonie

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Na widżecie, który już jest zbudowany, `merge_style({"basis": 10, "grow": 0})` dodaje wskazówki do tego, co już ma.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `spacing` | `0` | Puste komórki między dwoma widocznymi dziećmi. |
| `justify` | `"start"` | `start`, `center` lub `end`: gdzie stoją dzieci, gdy żadne nie rośnie i nie wypełniają wiersza. |

Każde dziecko niesie dwie wskazówki stylu, odczytywane przez układ:

| Wskazówka | Domyślnie | Co to jest |
|---|---|---|
| `basis` | `0` | Komórki, o które dziecko prosi, przyznawane najpierw, po kolei. |
| `grow` | `1` | Jego waga w tym, co zostaje po przyznaniu wszystkich `basis`; `0` zatrzymuje je przy jego `basis`. |

Ukryte dziecko nie dostaje miejsca ani odstępu. Zmiana stylu lub ukrycie dziecka układa pozostałe od nowa.

## Zobacz też

- [`HorizontalLayout` w dokumentacji biblioteki](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md#układy)
