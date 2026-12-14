<!-- source: 5cc31465d886 -->
# ChoiceField

Sebuah keterangan, sebuah [ChoiceLine](choice-line.md) dan tombol `▐↓▌` yang menurunkan pilihannya, dalam satu baris:
sebuah [Field](field.md) yang nilainya hanya boleh salah satu dari daftar tetap. Hanya markup, sebuah
`HorizontalLayout` berisi tiga.

![Dua bidang pilihan dalam kotak dialog, pemilik "root" dan grup "staff"](../../en/widgets/shots/choice-field.svg)

## Dalam markup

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

`value` dan `choices` adalah alias dari milik baris dan tombolnya, sehingga pemanggil tidak pernah perlu menjangkau ke
dalam: `dialog.owner.value`. Sebuah alias baru mencapai targetnya setelah bidang itu membangun anak-anaknya, jadi
setel keduanya setelah membuatnya, bukan sebagai argumen kata kunci konstruktor.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `label_text` | `""` | Keterangannya, dengan satu huruf `~A~` yang memfokuskan baris. |
| `label_width` | `12` | Jumlah kolom yang dipakai keterangan sebelum baris. |
| `value` | `""` | Teks di dalam baris: salah satu dari `choices`, atau nilai awal yang diberikan. |
| `choices` | `[]` | Apa yang diturunkan oleh tombol. |
| `key` | `""` | Apa yang disuntingnya, menurut nama, untuk halaman yang mengisi dan mengumpulkan bidang-bidangnya. |

Tingginya satu baris; jangan tulis `height: 1` di bawahnya. Anak-anaknya adalah `caption`, `entry` dan `history`.

## Tombol

Seperti milik [ChoiceLine](choice-line.md): setiap tombol kecuali Tab, Shift+Tab, Esc, Up, Down dan Alt+huruf
menurunkan daftar, dan tombol yang dapat dicetak mencarinya. Alt dan huruf keterangan menempatkan papan ketik di
baris itu.

## Lihat juga

- [`ChoiceField` di referensi pustaka](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
