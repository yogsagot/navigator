<!-- source: 6d035ea79436 -->
# RadioButtons

Diňe biri saýlanýan saýlawlaryň sütüni: Turbo Vision-yň `TRadioButtons`-y. Onuň `value`-i saýlananyň indeksidir.
Ol [Cluster](cluster.md)-dyr, [CheckBoxes](check-boxes.md) ýaly.

![Dialog penjiresinde üç radio düwme, ikinjisi saýlanan](../../en/widgets/shots/radio-buttons.svg)

## Belgilemede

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

## Python-da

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

Jogaby indeks ýa-da onuň ýazgysy hökmünde okaň:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Ýazgylar, her biri hökman däl `~A~` harpy bilen. |
| `value` | `0` | Saýlanan elementiň indeksi. |
| `sel` | `0` | Klawiaturanyň duran elementi; bu ýerde ony süýşürmek elementi hem saýlaýar. |
| `enable_mask` | `-1` | Saýlap bolýan elementler, her biri üçin bir bit; arassalanan bit elementi çal edýär. |
| `tooltips` | `[]` | Her elementiň maslahaty, `items` bilen deň tertipde. |
| `choice` | | Saýlanan ýazgy, `~` belgisiz (diňe okamak üçin). |

`height`-iň sygdyryşyndan köp setirler başga sütünde dowam edýär.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Up, Down, Home, End | Hereket etmek we geçilen elementi saýlamak |
| Left, Right | Birnäçe sütün bolanda, indiki sütün |
| Space | Elementi saýlamak |
| Alt+harp, harp | Ýazgysynda şol harp bellenen elementi saýlamak |

Basmak syçan görkezijisiniň astyndaky elementi saýlaýar.

## Şeýle hem serediň

- [`RadioButtons` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
