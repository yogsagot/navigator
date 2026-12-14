<!-- source: 2238d4e7a151 -->
# TimeField

Başlıq, vaxt saxlayan sətir və seçmək üçün saat siferblatını açan `▐↓▌` düyməsi: [Field](field.md), tarixçə
düyməsi isə [TimeButton](time-button.md)-dur. Sətir rəqəmləri `time_format`-ın verdiyi yerlərdə olan
[MaskedLine](masked-line.md)-dır.

![Dialoqda 09:30:00 saxlayan vaxt sahəsi](../../en/widgets/shots/time-field.svg)

## Nişanlamada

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

[DateField](date-field.md) kimi, `TimeField`-in də öz hündürlüyü yoxdur: `height: 1` yazın. `value` sətrin
`time_format`-ın yazılışında mətnidir; onu sahə qurulduqdan sonra təyin edin.

12 saatlıq format (`%I:%M %p`) `am`/`pm` ilə oxunur və yazılır; `%S` olmayan format saniyələri siferblatdan da
çıxarır.

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `label_text` | `""` | Başlıq, bir `~A~` hissəsi ilə. |
| `label_width` | `12` | Sətir başlamazdan əvvəl başlığın neçə sütun tutduğu. |
| `time_format` | `"%H:%M:%S"` | Sətrin vaxtı necə yazdığı, `strftime`-ın direktivləri ilə. |
| `value` | `""` | Sətirdəki mətn (onun `MaskedLine`-ının `value`-sunun ləqəbi). |

Onun uşaq elementlərinin id-ləri var: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) və
`picker` ([TimeButton](time-button.md)).

## Düymələr

| Düymə | Nə edir |
|---|---|
| rəqəmlər | Formatın verdiyi yerlərin üzərinə yazılır |
| Up, Down | Vaxtı karetin altındakı mövqe qədər dəyişmək, sutka boyu dövrə vuraraq |
| Alt+Down | Saat siferblatını açmaq |
| Alt+hərf | Başlığın işarələnmiş hərfi sətri fokuslayır |

Dəyişmə saat kimi keçirir: `23:59:30` üstəgəl bir dəqiqə `00:00:30`-dur.

## Həmçinin baxın

- [`TimeField` kitabxana arayışında](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
