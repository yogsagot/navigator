<!-- source: 6d035ea79436 -->
# RadioButtons

Valintojen sarake, josta täsmälleen yksi on valittuna: Turbo Visionin `TRadioButtons`. Sen `value` on valitun
indeksi. [Cluster](cluster.md), kuten [CheckBoxes](check-boxes.md).

![Kolme valintapainiketta valintaikkunassa, toinen valittuna](../../en/widgets/shots/radio-buttons.svg)

## Merkintäkielellä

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

## Pythonilla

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

Lue vastaus indeksinä tai sen tekstinä:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Tekstit, kussakin valinnainen `~A~`-kirjain. |
| `value` | `0` | Valitun kohdan indeksi. |
| `sel` | `0` | Kohta, jolla näppäimistö on; tässä sen siirtäminen valitsee myös kohdan. |
| `enable_mask` | `-1` | Valittavissa olevat kohdat, bitti kutakin kohden; nollattu bitti harmaannuttaa kohdan. |
| `tooltips` | `[]` | Kunkin kohdan työkaluvihje, `items`-luettelon tahdissa. |
| `choice` | | Valittu teksti ilman `~`-merkkiään (vain luku). |

Rivit, jotka eivät mahdu `height`-korkeuteen, jatkuvat seuraavassa sarakkeessa.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down, Home, End | Liikkuu ja valitsee kohdan, jolle siirrytään |
| Left, Right | Seuraava sarake, kun niitä on useita |
| Space | Valitsee kohdan |
| Alt+kirjain, kirjain | Valitsee kohdan, jonka teksti merkitsee sen |

Napsautus valitsee osoittimen alla olevan kohdan.

## Katso myös

- [`RadioButtons` kirjastoviitteessä](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
