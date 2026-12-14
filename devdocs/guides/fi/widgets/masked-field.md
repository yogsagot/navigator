<!-- source: 36b89890519f -->
# MaskedField

Teksti ja [MaskedLine](masked-line.md) vierekkäin: numerot kiinteissä paikoissa, eikä mitään muuta.
[Field](field.md)-kentän muoto ilman historiapainiketta.

![Maskattu kenttä valintaikkunassa, sisältönä kellonaika](../../en/widgets/shots/masked-field.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Pythonilla

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` ulottuu sisällä olevaan riviin (`field.entry.value`) kumpaankin suuntaan.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `value` | `""` | Rivin teksti (`entry.value`-ominaisuuden alias). |
| `label_text` | `""` | Teksti, jossa on yksi `~A~`-jakso. |
| `label_width` | `12` | Sarakkeet, jotka teksti vie ennen rivin alkua. |
| `mask` | `""` | Muoto: `9` on numeron paikka, kaikki muu kirjaimellinen merkki. |
| `base` | `10` | Mitä numeroita paikka hyväksyy, `0`–`base - 1`. |
| `page_keys` | `True` | Muuttavatko PgUp ja PgDn riviä kymmenellä vai välittävätkö ne näppäimen eteenpäin ulospäin. |
| `key` | `""` | Mitä kenttä muokkaa, nimeltä, sivulle, joka antaa kentilleen alkuarvot ja kerää ne. |

Sen osilla on tunnisteet: `caption` (`Label`) ja `entry` (`MaskedLine`).

## Näppäimet

Alt+kirjain siirtää näppäimistön riville; kaikki muut näppäimet kuuluvat [MaskedLine](masked-line.md)-riville.

## Katso myös

- [`MaskedField` kirjastoviitteessä](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
