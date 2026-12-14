<!-- source: 6d035ea79436 -->
# RadioButtons

En kolonne af valgmuligheder, hvoraf præcis én er valgt: Turbo Visions `TRadioButtons`. Dens `value` er indekset
for den valgte. En [Cluster](cluster.md), ligesom [CheckBoxes](check-boxes.md) er.

![Tre radioknapper i en dialogboks, den anden valgt](../../en/widgets/shots/radio-buttons.svg)

## I markup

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

Læs svaret som et indeks eller som dets tekst:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | Teksterne, hver med et valgfrit `~A~`-bogstav. |
| `value` | `0` | Indekset for det valgte element. |
| `sel` | `0` | Det element, tastaturet står på; her vælger flytningen også elementet. |
| `enable_mask` | `-1` | De elementer, der kan vælges, en bit hver; en nulstillet bit gør elementet gråt. |
| `tooltips` | `[]` | Hvert elements tooltip, i takt med `items`. |
| `choice` | | Den valgte tekst, uden sit `~`-mærke (skrivebeskyttet). |

Flere rækker, end `height` rummer, fortsætter i en ny kolonne.

## Taster

| Tast | Hvad den gør |
|---|---|
| Up, Down, Home, End | Flyt, og vælg det element, der flyttes til |
| Left, Right | Den næste kolonne, når der er flere |
| Space | Vælg elementet |
| Alt+bogstav, bogstav | Vælg det element, hvis tekst markerer bogstavet |

Et klik vælger elementet under musemarkøren.

## Se også

- [`RadioButtons` i biblioteksreferencen](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
