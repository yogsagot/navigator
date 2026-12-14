<!-- source: 2238d4e7a151 -->
# TimeField

Sebuah keterangan, sebuah baris berisi waktu, dan tombol `▐↓▌` yang menurunkan muka jam untuk memilih waktu darinya:
sebuah [Field](field.md) yang tombol riwayatnya adalah [TimeButton](time-button.md). Barisnya adalah
[MaskedLine](masked-line.md) dengan digit di posisi yang ditentukan `time_format`.

![Bidang waktu berisi 09:30:00 dalam kotak dialog](../../en/widgets/shots/time-field.svg)

## Dalam markup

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

Seperti [DateField](date-field.md), `TimeField` tidak memiliki tinggi sendiri: tulislah `height: 1`. `value` adalah
teks baris itu dalam ejaan `time_format`; setel nilainya setelah bidang itu dibangun.

Format 12 jam (`%I:%M %p`) dibaca dan ditulis dengan `am`/`pm`; format tanpa `%S` juga meniadakan detik dari muka
jam.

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

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `label_text` | `""` | Keterangannya, dengan satu rangkaian `~A~`. |
| `label_width` | `12` | Berapa kolom yang diambil keterangan sebelum baris dimulai. |
| `time_format` | `"%H:%M:%S"` | Cara baris mengeja waktu, dalam direktif `strftime`. |
| `value` | `""` | Teks di dalam baris (alias dari `value` milik `MaskedLine`-nya). |

Anak-anaknya memiliki id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dan `picker`
([TimeButton](time-button.md)).

## Tombol

| Tombol | Fungsinya |
|---|---|
| digit | Diketik menimpa posisi yang ditentukan format |
| Up, Down | Menaikkan atau menurunkan waktu menurut posisi di bawah caret (tanda sisip), berputar melewati batas hari |
| Alt+Down | Menurunkan muka jam |
| Alt+huruf | Huruf yang ditandai pada keterangan memfokuskan baris |

Penaikan merambat seperti pada jam: `23:59:30` ditambah satu menit menjadi `00:00:30`.

## Lihat juga

- [`TimeField` di referensi pustaka](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
