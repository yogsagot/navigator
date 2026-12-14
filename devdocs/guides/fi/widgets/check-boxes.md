<!-- source: ab11515117ab -->
# CheckBoxes

Sarake toisistaan riippumattomia päälle/pois-ruutuja: Turbo Visionin `TCheckBoxes`. Sen `value` on yksi luku, bitti
kohtaa kohden, joten kolme ruutua, joista ensimmäinen ja viimeinen on valittu, luetaan `0b101`. Se on
[Cluster](cluster.md), kuten [RadioButtons](radio-buttons.md).

![Kolme valintaruutua valintaikkunassa: ensimmäinen ja viimeinen valittuina, keskimmäinen sekatilassa](../../en/widgets/shots/check-boxes.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Aseta valinnat Pythonista lukuna: `dialog.options.value = 0b101`.

## Pythonilla

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Lue arvo takaisin bitin tai tekstin perusteella:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` näyttää ruudun muodossa `[?]`, ei päällä eikä pois: yksi valintaikkuna useamman keskenään eriävän asian
yllä. Tällainen bitti on `value`-arvossa pois päältä. Painallus vie sen päälle; `tristate`-arvon bitti voi palata
taas tilaan `[?]`.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Tekstit, kussakin valinnainen `~A~`-kirjain. |
| `value` | `0` | Valitut ruudut, bitti *i* kohdalle *i*. |
| `mixed` | `0` | Ruudut, jotka näytetään muodossa `[?]`. |
| `tristate` | `0` | Ruudut, jotka painallus voi palauttaa tilaan `[?]`. |
| `sel` | `0` | Kohta, jolla näppäimistö on; sen siirtäminen ei valitse mitään. |
| `enable_mask` | `-1` | Kohdat, joita voi muuttaa, bitti kutakin kohden; nollattu bitti himmentää kohdan. |
| `tooltips` | `[]` | Kunkin kohdan työkaluvihje, samassa järjestyksessä kuin `items`. |
| `checked` | | Valittujen kohtien tekstit ilman `~`-merkkejä (vain luku). |

Rivit, jotka eivät mahdu `height`-korkeuteen, jatkuvat seuraavassa sarakkeessa. Merkit noudattavat sovelluksen
valitsinta `--marks` (`[X]`, `[■]`...) tai tyyliominaisuutta `look`.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Up, Down, Home, End | Siirtyy kohtien välillä |
| Left, Right | Seuraava sarake, kun sarakkeita on useita |
| Space | Valitsee kohdan tai poistaa valinnan |
| Alt+kirjain, kirjain | Valitsee kohdan, jonka teksti merkitsee kirjaimen, tai poistaa sen valinnan |

Napsautus valitsee osoittimen alla olevan kohdan tai poistaa sen valinnan.

## Katso myös

- [`CheckBoxes` kirjastoviitteessä](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
