<!-- source: 36b89890519f -->
# MaskedField

Kapsyen dan [MaskedLine](masked-line.md) bersebelahan: digit di tempat-tempat yang tetap, dan tiada yang lain. Bentuk
[Field](field.md), tanpa butang sejarah.

![Medan bertopeng dalam kotak dialog yang memegang masa](../../en/widgets/shots/masked-field.svg)

## Dalam penanda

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

`value` mencapai baris di dalamnya (`field.entry.value`) dalam kedua-dua arah.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `value` | `""` | Teks dalam baris itu (alias bagi `entry.value`). |
| `label_text` | `""` | Kapsyen, dengan satu jujukan `~A~`. |
| `label_width` | `12` | Lajur yang diambil oleh kapsyen sebelum baris bermula. |
| `mask` | `""` | Bentuknya: `9` ialah tempat sebuah digit, apa-apa yang lain ialah literal. |
| `base` | `10` | Digit yang diterima oleh sesuatu tempat, `0` hingga `base - 1`. |
| `page_keys` | `True` | Sama ada PgUp dan PgDn menambah atau mengurangkan baris itu sebanyak sepuluh, atau menyerahkannya ke luar. |
| `key` | `""` | Apa yang disunting oleh medan itu, mengikut nama, untuk halaman yang mengisi dan mengumpul medan-medannya. |

Bahagian-bahagiannya mempunyai id: `caption` (`Label`) dan `entry` (`MaskedLine`).

## Kekunci

Alt+huruf meletakkan papan kekunci dalam baris itu; setiap kekunci lain ialah milik [MaskedLine](masked-line.md).

## Lihat juga

- [`MaskedField` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
