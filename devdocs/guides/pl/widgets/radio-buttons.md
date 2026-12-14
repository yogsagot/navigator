<!-- source: 6d035ea79436 -->
# RadioButtons

Kolumna opcji, z których wybrana jest dokładnie jedna: `TRadioButtons` z Turbo Vision. Jej `value` to indeks
wybranej opcji. To [Cluster](cluster.md), tak jak [CheckBoxes](check-boxes.md).

![Trzy przyciski opcji w oknie dialogowym, wybrany drugi](../../en/widgets/shots/radio-buttons.svg)

## W znacznikach

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## W Pythonie

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Odpowiedź można odczytać jako indeks albo jako jej podpis:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Podpisy, każdy z opcjonalną literą `~A~`. |
| `value` | `0` | Indeks wybranej pozycji. |
| `sel` | `0` | Pozycja, na której jest klawiatura; tutaj przesunięcie jej także wybiera pozycję. |
| `enable_mask` | `-1` | Pozycje, które można wybrać, po bicie na każdą; wyzerowany bit wyszarza pozycję. |
| `tooltips` | `[]` | Podpowiedź (tooltip) każdej pozycji, równolegle do `items`. |
| `choice` | | Wybrany podpis, bez znaku `~` (tylko do odczytu). |

Wiersze, które nie mieszczą się w `height`, przechodzą do kolejnej kolumny.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down, Home, End | Ruch i wybór pozycji, na którą się przeszło |
| Left, Right | Następna kolumna, gdy jest ich kilka |
| Space | Wybiera pozycję |
| Alt+litera, litera | Wybiera pozycję, której podpis ją wyróżnia |

Kliknięcie wybiera pozycję pod wskaźnikiem.

## Zobacz też

- [`RadioButtons` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
