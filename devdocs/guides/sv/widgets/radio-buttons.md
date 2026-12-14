<!-- source: 6d035ea79436 -->
# RadioButtons

En kolumn med val där exakt ett är taget: Turbo Visions `TRadioButtons`. Dess `value` är index för det som är
taget. Ett [Cluster](cluster.md), liksom [CheckBoxes](check-boxes.md).

![Tre alternativknappar i en dialogruta, den andra vald](../../en/widgets/shots/radio-buttons.svg)

## I märkspråket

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

Läs svaret som ett index eller som dess rubrik:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | Rubrikerna, var och en med en valfri `~A~`-bokstav. |
| `value` | `0` | Index för det valda alternativet. |
| `sel` | `0` | Alternativet som tangentbordet står på; här väljer en förflyttning också alternativet. |
| `enable_mask` | `-1` | Alternativen som kan väljas, en bit vardera; en nollställd bit gråar alternativet. |
| `tooltips` | `[]` | Varje alternativs verktygstips, i takt med `items`. |
| `choice` | | Den valda rubriken, utan sin `~`-markering (skrivskyddad). |

Fler rader än `height` rymmer fortsätter i en ny kolumn.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Up, Down, Home, End | Flytta och välj alternativet som flyttats till |
| Left, Right | Nästa kolumn, när det finns flera |
| Space | Välj alternativet |
| Alt+bokstav, bokstav | Välj det alternativ vars rubrik markerar bokstaven |

Ett klick väljer alternativet under muspekaren.

## Se även

- [`RadioButtons` i biblioteksreferensen](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
