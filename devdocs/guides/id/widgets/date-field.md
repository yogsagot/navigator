<!-- source: 9a294b3f4fbf -->
# DateField

Keterangan, baris yang memuat tanggal, dan tombol `▐↓▌` yang menurunkan kalender untuk memilih tanggal: sebuah
[Field](field.md) yang tombol riwayatnya adalah [DateButton](date-button.md). Barisnya adalah
[MaskedLine](masked-line.md) dengan digit di tempat-tempat yang ditentukan oleh `date_format`.

![Bidang tanggal berisi 15-03-2026 dalam sebuah kotak dialog](../../en/widgets/shots/date-field.svg)

## Dalam markup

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

Berbeda dengan [Field](field.md), `DateField` tidak memiliki tinggi sendiri: tulislah `height: 1`. `value` adalah
teks baris itu, dalam ejaan `date_format`. Isilah dari Python (`dialog.due.value = "15-03-2026"`) dan bacalah
kembali dengan cara yang sama; `datetime.datetime.strptime(value, format)` mengubahnya menjadi tanggal.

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

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `label_text` | `""` | Keterangannya, dengan satu penanda `~A~`. |
| `label_width` | `12` | Berapa kolom yang diambil keterangan sebelum baris dimulai. |
| `date_format` | `"%d-%m-%Y"` | Cara baris menuliskan tanggal, dalam direktif `strftime`. |
| `value` | `""` | Teks di dalam baris (alias dari `value` milik `MaskedLine`-nya). |

Anak-anaknya memiliki id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dan `picker`
([DateButton](date-button.md)).

## Tombol

| Tombol | Fungsinya |
|---|---|
| digit | Diketik di tempat-tempat yang ditentukan formatnya |
| Up, Down | Mengubah tanggal menurut bagian di bawah caret: satu atau sepuluh hari, satu atau sepuluh bulan, satu sampai seribu tahun |
| Alt+Down | Menurunkan kalender |
| Alt+huruf | Huruf bertanda pada keterangan memindahkan fokus ke baris itu |

Perubahan bertahap meneruskan nilai seperti kalender: `31-10-2026` ditambah satu hari menjadi `01-11-2026`.

## Lihat juga

- [`DateField` di referensi pustaka](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
