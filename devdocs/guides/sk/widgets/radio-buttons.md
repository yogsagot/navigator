<!-- source: 6d035ea79436 -->
# RadioButtons

Stĺpec možností, z ktorých je zvolená práve jedna: `TRadioButtons` z Turbo Vision. Jeho `value` je index zvolenej
možnosti. Je to [Cluster](cluster.md), rovnako ako [CheckBoxes](check-boxes.md).

![Tri prepínače v dialógovom okne, zvolený druhý](../../en/widgets/shots/radio-buttons.svg)

## V značkovaní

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

## V Pythone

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

Odpoveď prečítajte ako index alebo ako jej popis:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Popisy, každý s voliteľným písmenom `~A~`. |
| `value` | `0` | Index zvolenej položky. |
| `sel` | `0` | Položka, na ktorej je klávesnica; tu jej presunutie položku zároveň zvolí. |
| `enable_mask` | `-1` | Položky, ktoré možno zvoliť, po jednom bite; vynulovaný bit položku zošedí. |
| `tooltips` | `[]` | Bublinová nápoveda každej položky, v súlade s `items`. |
| `choice` | | Zvolený popis bez značky `~` (len na čítanie). |

Riadky, ktoré sa do `height` nezmestia, pokračujú v ďalšom stĺpci.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Up, Down, Home, End | Pohyb a zvolenie položky, na ktorú sa presunie |
| Left, Right | Ďalší stĺpec, keď ich je viac |
| Space | Zvolí položku |
| Alt+písmeno, písmeno | Zvolí položku, ktorej popis ho má vyznačené |

Kliknutie zvolí položku pod ukazovateľom.

## Pozri tiež

- [`RadioButtons` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
