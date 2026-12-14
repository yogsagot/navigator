<!-- source: 6d035ea79436 -->
# RadioButtons

En kolonne med valg der nøyaktig ett er tatt: Turbo Visions `TRadioButtons`. `value` er indeksen til det som er tatt. En [Cluster](cluster.md), slik [CheckBoxes](check-boxes.md) er.

![Tre alternativknapper i en dialogboks, der den andre er tatt](../../en/widgets/shots/radio-buttons.svg)

## I markering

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

## I Python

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

Les svaret som en indeks eller som teksten:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | Tekstene, hver med en valgfri `~A~`-bokstav. |
| `value` | `0` | Indeksen til elementet som er tatt. |
| `sel` | `0` | Elementet tastaturet står på; her tar en flytting også elementet. |
| `enable_mask` | `-1` | Elementene som kan tas, én bit hver; en nullstilt bit gjør elementet grått. |
| `tooltips` | `[]` | Verktøytipset til hvert element, i takt med `items`. |
| `choice` | | Teksten som er tatt, uten `~`-merket (skrivebeskyttet). |

Flere rader enn `height` har plass til, fortsetter i en ny kolonne.

## Taster

| Tast | Hva den gjør |
|---|---|
| Up, Down, Home, End | Flytt, og ta elementet det flyttes til |
| Left, Right | Neste kolonne, når det er flere |
| Space | Ta elementet |
| Alt+bokstav, bokstav | Ta elementet der teksten markerer den |

Et klikk tar elementet under pekeren.

## Se også

- [`RadioButtons` i bibliotekreferansen](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
