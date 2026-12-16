<!-- source: 6d035ea79436 -->
# RadioButtons

Dálkur valkosta þar sem nákvæmlega einn er valinn: `TRadioButtons` Turbo Vision. `value` hans er vísir þess sem er
valinn. [Cluster](cluster.md), eins og [CheckBoxes](check-boxes.md).

![Þrír valhnappar í svarglugga, sá í miðjunni valinn](../../en/widgets/shots/radio-buttons.svg)

## Í ívafi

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

## Í Python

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

Lestu svarið sem vísi eða sem yfirskrift hans:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | Yfirskriftirnar, hver með valfrjálsum staf `~A~`. |
| `value` | `0` | Vísir atriðisins sem er valið. |
| `sel` | `0` | Atriðið sem lyklaborðið er á; hér velur það atriðið líka að færa það. |
| `enable_mask` | `-1` | Atriðin sem hægt er að velja, einn biti hvert; hreinsaður biti gráar atriðið. |
| `tooltips` | `[]` | Ábending hvers atriðis, í takt við `items`. |
| `choice` | | Yfirskriftin sem er valin, án merkisins `~` (aðeins lesanleg). |

Fleiri línur en `height` rúmar halda áfram í öðrum dálki.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Up, Down, Home, End | Færir, og velur atriðið sem fært er á |
| Left, Right | Næsti dálkur, þegar þeir eru fleiri en einn |
| Space | Velur atriðið |
| Alt+stafur, stafur | Velur atriðið sem merkir hann í yfirskrift sinni |

Smellur velur atriðið undir músarbendlinum.

## Sjá einnig

- [`RadioButtons` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
