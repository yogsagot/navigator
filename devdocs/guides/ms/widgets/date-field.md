<!-- source: 9a294b3f4fbf -->
# DateField

Kapsyen, baris yang memegang tarikh dan butang `▐↓▌` yang melungsurkan kalendar untuk memilih tarikh: sebuah
[Field](field.md) yang butang sejarahnya ialah [DateButton](date-button.md). Baris itu ialah
[MaskedLine](masked-line.md) dengan digit di tempat-tempat yang ditetapkan oleh `date_format`.

![Medan tarikh yang memegang 15-03-2026 dalam kotak dialog](../../en/widgets/shots/date-field.svg)

## Dalam penanda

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

Tidak seperti [Field](field.md), `DateField` tidak mempunyai ketinggiannya sendiri: tulis `height: 1`. `value` ialah
teks baris itu, dalam ejaan `date_format`. Isikannya dari Python (`dialog.due.value = "15-03-2026"`) dan bacanya
semula dengan cara yang sama; `datetime.datetime.strptime(value, format)` menukarkannya menjadi tarikh.

## Dalam Python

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `label_text` | `""` | Kapsyen, dengan satu jujukan `~A~`. |
| `label_width` | `12` | Bilangan lajur yang diambil oleh kapsyen sebelum baris bermula. |
| `date_format` | `"%d-%m-%Y"` | Cara baris itu mengeja tarikh, dalam arahan `strftime`. |
| `value` | `""` | Teks dalam baris itu (alias bagi `value` milik `MaskedLine` di dalamnya). |

Anak-anaknya mempunyai id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dan `picker`
([DateButton](date-button.md)).

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| digit | Ditaip di atas tempat-tempat yang ditetapkan oleh format |
| Up, Down | Menambah atau mengurangkan tarikh mengikut tempat di bawah caret: sehari atau sepuluh, sebulan atau sepuluh, setahun hingga seribu |
| Alt+Down | Melungsurkan kalendar |
| Alt+huruf | Huruf bertanda kapsyen memberi fokus kepada baris itu |

Langkah itu dibawa ke hadapan seperti kalendar: `31-10-2026` tambah sehari ialah `01-11-2026`.

## Lihat juga

- [`DateField` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
