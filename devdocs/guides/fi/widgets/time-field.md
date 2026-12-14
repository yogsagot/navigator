<!-- source: 2238d4e7a151 -->
# TimeField

Teksti, kellonajan sisältävä rivi ja `▐↓▌`-painike, joka avaa alas kellotaulun ajan poimimiseen: [Field](field.md),
jonka historiapainike on [TimeButton](time-button.md). Rivi on [MaskedLine](masked-line.md), jossa numerot ovat
paikoissa, jotka `time_format` niille antaa.

![Aikakenttä, jossa on 09:30:00, valintaikkunassa](../../en/widgets/shots/time-field.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Kuten [DateField](date-field.md), `TimeField` ei määrää omaa korkeuttaan: kirjoita `height: 1`. `value` on rivin teksti
`time_format`-muodon kirjoitusasussa; aseta se, kun kenttä on rakennettu.

12 tunnin muoto (`%I:%M %p`) luetaan ja kirjoitetaan `am`/`pm`-merkinnöin; muoto ilman `%S`:ää jättää sekunnit pois
myös kellotaulusta.

## Pythonilla

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `label_text` | `""` | Teksti, jossa on yksi `~A~`-jakso. |
| `label_width` | `12` | Montako saraketta teksti vie ennen rivin alkua. |
| `time_format` | `"%H:%M:%S"` | Miten rivi kirjoittaa kellonajan, `strftime`-direktiiveillä. |
| `value` | `""` | Rivin teksti (sen `MaskedLine`-rivin `value`-arvon alias). |

Sen lapsilla on tunnisteet: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ja `picker`
([TimeButton](time-button.md)).

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| numerot | Kirjoitetaan muodon niille antamien paikkojen päälle |
| Up, Down | Muuttaa aikaa tekstikohdistimen alla olevan paikan verran, vuorokauden ympäri kiertäen |
| Alt+Down | Avaa kellotaulun alas |
| Alt+kirjain | Tekstin merkitty kirjain kohdistaa rivin |

Muuttaminen siirtää ylivuodon kuten kello: `23:59:30` plus minuutti on `00:00:30`.

## Katso myös

- [`TimeField` kirjastoviitteessä](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
