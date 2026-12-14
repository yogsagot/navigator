<!-- source: 5cc31465d886 -->
# ChoiceField

Kapsyen, sebuah [ChoiceLine](choice-line.md) dan butang `▐↓▌` yang melungsurkan pilihannya, dalam satu baris: sebuah [Field](field.md) yang nilainya hanya boleh salah satu daripada senarai tetap. Penanda semata-mata, sebuah `HorizontalLayout` yang mengandungi tiga.

![Dua medan pilihan dalam kotak dialog, pemilik "root" dan kumpulan "staff"](../../en/widgets/shots/choice-field.svg)

## Dalam penanda

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Dalam Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` dan `choices` ialah alias kepada milik baris dan butang itu, jadi pemanggil tidak perlu mencapai ke dalamnya: `dialog.owner.value`. Alias hanya sampai ke sasarannya setelah medan itu membina anak-anaknya, jadi tetapkannya selepas membinanya, bukan sebagai argumen kata kunci pembina.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `label_text` | `""` | Kapsyen, dengan satu huruf `~A~` yang memfokuskan baris itu. |
| `label_width` | `12` | Bilangan lajur yang diambil oleh kapsyen sebelum baris itu. |
| `value` | `""` | Teks dalam baris itu: salah satu daripada `choices`, atau nilai yang diberikan kepadanya pada mulanya. |
| `choices` | `[]` | Apa yang dilungsurkan oleh butang itu. |
| `key` | `""` | Apa yang disuntingnya, mengikut nama, bagi halaman yang mengisi dan mengumpul medan-medannya. |

Ia setinggi satu baris; jangan tulis `height: 1` di bawahnya. Anak-anaknya ialah `caption`, `entry` dan `history`.

## Kekunci

Seperti [ChoiceLine](choice-line.md): setiap kekunci kecuali Tab, Shift+Tab, Esc, Up, Down dan Alt+huruf melungsurkan senarai, dan kekunci boleh cetak mencari di dalamnya. Alt dan huruf kapsyen meletakkan papan kekunci dalam baris itu.

## Lihat juga

- [`ChoiceField` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
