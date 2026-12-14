<!-- source: 2238d4e7a151 -->
# TimeField

Kapsyen, baris yang memegang masa dan butang `▐↓▌` yang melungsurkan muka jam untuk memilih masa: sebuah [Field](field.md) yang butang sejarahnya ialah [TimeButton](time-button.md). Baris itu ialah [MaskedLine](masked-line.md) dengan digit di tempat yang diberikan oleh `time_format`.

![Medan masa yang memegang 09:30:00 dalam kotak dialog](../../en/widgets/shots/time-field.svg)

## Dalam penanda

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

Seperti [DateField](date-field.md), `TimeField` tidak mempunyai ketinggian sendiri: tulis `height: 1`. `value` ialah teks baris itu dalam ejaan `time_format`; tetapkannya sebaik sahaja medan itu dibina.

Format 12 jam (`%I:%M %p`) dibaca dan ditulis dengan `am`/`pm`; format tanpa `%S` turut meninggalkan saat daripada muka jam.

## Dalam Python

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `label_text` | `""` | Kapsyen, dengan satu jujukan `~A~`. |
| `label_width` | `12` | Berapa lajur yang diambil oleh kapsyen sebelum baris bermula. |
| `time_format` | `"%H:%M:%S"` | Cara baris mengeja masa, dalam arahan `strftime`. |
| `value` | `""` | Teks dalam baris (alias bagi `value` `MaskedLine`nya). |

Anak-anaknya mempunyai id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dan `picker` ([TimeButton](time-button.md)).

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| digit | Ditaip di atas tempat yang diberikan oleh format |
| Up, Down | Melangkah masa mengikut kedudukan di bawah caret, berpusing semula sekitar hari |
| Alt+Down | Melungsurkan muka jam |
| Alt+huruf | Huruf bertanda pada kapsyen memfokuskan baris itu |

Langkahan membawa baki seperti jam: `23:59:30` tambah seminit ialah `00:00:30`.

## Lihat juga

- [`TimeField` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
