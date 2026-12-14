<!-- source: 9a294b3f4fbf -->
# DateField

Teksti, päivämäärää sisältävä rivi ja `▐↓▌`-painike, joka avaa alas kalenterin, josta päivämäärän voi valita:
[Field](field.md), jonka historiapainike on [DateButton](date-button.md). Rivi on [MaskedLine](masked-line.md),
jossa numerot ovat paikoissa, jotka `date_format` niille antaa.

![Päivämääräkenttä, jossa on 15-03-2026, valintaikkunassa](../../en/widgets/shots/date-field.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Toisin kuin [Field](field.md)-widgetillä, `DateField`-widgetillä ei ole omaa korkeutta: kirjoita `height: 1`.
`value` on rivin teksti `date_format`-muodon mukaan kirjoitettuna. Anna sille alkuarvo Pythonista
(`dialog.due.value = "15-03-2026"`) ja lue se takaisin samalla tavalla; `datetime.datetime.strptime(value, format)`
muuttaa sen päivämääräksi.

## Pythonilla

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `label_text` | `""` | Teksti, jossa on yksi `~A~`-jakso. |
| `label_width` | `12` | Montako saraketta teksti vie ennen rivin alkua. |
| `date_format` | `"%d-%m-%Y"` | Miten rivi kirjoittaa päivämäärän, `strftime`-direktiiveinä. |
| `value` | `""` | Rivin teksti (sen `MaskedLine`-rivin `value`-ominaisuuden alias). |

Sen lapsilla on tunnisteet: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ja `picker`
([DateButton](date-button.md)).

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| numerot | Kirjoitetaan niihin paikkoihin, jotka muoto niille antaa |
| Up, Down | Muuttaa päivämäärää tekstikohdistimen alla olevan paikan mukaan: päivä tai kymmenen, kuukausi tai kymmenen, vuosi tuhanteen asti |
| Alt+Down | Avaa kalenterin alas |
| Alt+kirjain | Tekstin merkitty kirjain siirtää kohdistuksen riville |

Askellus siirtyy yli kuten kalenterissa: `31-10-2026` ja päivä on `01-11-2026`.

## Katso myös

- [`DateField` kirjastoviitteessä](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
