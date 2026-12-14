<!-- source: 2238d4e7a151 -->
# TimeField

Pealdis, kellaaega hoidev rida ja nupp `▐↓▌`, mis avab kellasihverplaadi, kust aeg valida: [Field](field.md), mille
ajaloonupp on [TimeButton](time-button.md). Rida on [MaskedLine](masked-line.md), mille numbrid on kohtadel, mille
`time_format` neile annab.

![Ajaväli väärtusega 09:30:00 dialoogiaknas](../../en/widgets/shots/time-field.svg)

## Märgistuses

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

Nagu [DateField](date-field.md)'il, pole ka `TimeField`'il oma kõrgust: kirjutage `height: 1`. `value` on rea tekst
`time_format`'i kirjapildis; seadke see siis, kui väli on ehitatud.

12-tunnist vormingut (`%I:%M %p`) loetakse ja kirjutatakse `am`/`pm`-iga; vorming ilma `%S`-ita jätab sekundid ka
sihverplaadilt välja.

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `label_text` | `""` | Pealdis ühe `~A~`-lõiguga. |
| `label_width` | `12` | Mitu veergu võtab pealdis enne rea algust. |
| `time_format` | `"%H:%M:%S"` | Kuidas rida kellaaega kirjutab, `strftime`'i direktiivides. |
| `value` | `""` | Rea tekst (selle `MaskedLine`'i omaduse `value` alias). |

Selle lastel on id-d: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ja `picker`
([TimeButton](time-button.md)).

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| numbrid | Trükitakse kohtadele, mille vorming neile annab |
| Up, Down | Muudab kellaaega tekstikursori all oleva koha võrra, jätkates ööpäeva ringis |
| Alt+Down | Avab kellasihverplaadi |
| Alt+täht | Pealdise märgitud täht annab fookuse reale |

Muutmine kannab üle nagu kell: `23:59:30` ja üks minut on `00:00:30`.

## Vaata ka

- [`TimeField` teegi teatmikus](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
