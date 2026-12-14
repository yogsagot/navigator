<!-- source: 36b89890519f -->
# MaskedField

Keterangan dan sebuah [MaskedLine](masked-line.md) berdampingan: digit di tempat-tempat yang tetap, dan tidak ada yang
lain. Bentuk [Field](field.md), tanpa tombol riwayat.

![Bidang bermasker dalam sebuah kotak dialog, berisi waktu](../../en/widgets/shots/masked-field.svg)

## Dalam markup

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

## Dalam Python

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

`value` menjangkau baris di dalamnya (`field.entry.value`) ke dua arah.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `value` | `""` | Teks di dalam baris (alias dari `entry.value`). |
| `label_text` | `""` | Keterangannya, dengan satu penanda `~A~`. |
| `label_width` | `12` | Jumlah kolom yang diambil keterangan sebelum baris dimulai. |
| `mask` | `""` | Bentuknya: `9` tempat sebuah digit, apa pun yang lain adalah literal. |
| `base` | `10` | Digit mana yang diterima sebuah tempat, `0` sampai `base - 1`. |
| `page_keys` | `True` | Apakah PgUp dan PgDn mengubah baris sebesar sepuluh, atau diteruskan ke luar. |
| `key` | `""` | Apa yang disunting field ini, menurut nama, untuk halaman yang mengisi dan mengumpulkan field-fieldnya. |

Bagian-bagiannya memiliki id: `caption` (`Label`) dan `entry` (`MaskedLine`).

## Tombol

Alt+huruf memindahkan papan ketik ke baris itu; setiap tombol lain adalah milik [MaskedLine](masked-line.md).

## Lihat juga

- [`MaskedField` di referensi pustaka](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
