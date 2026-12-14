<!-- source: 2238d4e7a151 -->
# TimeField

Uzraksts, rinda ar laiku un poga `▐↓▌`, kas nolaiž pulksteņa ciparnīcu, no kuras to izvēlēties: [Field](field.md),
kura vēstures poga ir [TimeButton](time-button.md). Rinda ir [MaskedLine](masked-line.md) ar cipariem vietās, ko
nosaka `time_format`.

![Laika lauks ar 09:30:00 dialogā](../../en/widgets/shots/time-field.svg)

## Iezīmēšanā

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

Tāpat kā [DateField](date-field.md), `TimeField` nav sava augstuma: rakstiet `height: 1`. `value` ir rindas teksts
`time_format` pierakstā; iestatiet to, kad lauks ir izveidots.

12 stundu formātu (`%I:%M %p`) lasa un raksta ar `am`/`pm`; formāts bez `%S` izlaiž sekundes arī no ciparnīcas.

## Python kodā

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `label_text` | `""` | Uzraksts ar vienu `~A~` posmu. |
| `label_width` | `12` | Cik kolonnu aizņem uzraksts, pirms sākas rinda. |
| `time_format` | `"%H:%M:%S"` | Kā rinda pieraksta laiku, `strftime` direktīvās. |
| `value` | `""` | Teksts rindā (tās `MaskedLine` `value` aizstājvārds). |

Tā bērniem ir id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) un `picker`
([TimeButton](time-button.md)).

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| cipari | Tiek rakstīti pāri vietām, ko tiem nosaka formāts |
| Up, Down | Maina laiku par vietu zem kursora, pārejot pāri diennakts robežai |
| Alt+Down | Nolaiž pulksteņa ciparnīcu |
| Alt+burts | Uzraksta atzīmētais burts fokusē rindu |

Pārnešana notiek kā pulkstenī: `23:59:30` plus minūte ir `00:00:30`.

## Skatīt arī

- [`TimeField` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
