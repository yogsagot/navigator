<!-- source: ab11515117ab -->
# CheckBoxes

Satu kolom kotak hidup/mati yang saling bebas: `TCheckBoxes` dari Turbo Vision. `value`-nya adalah satu angka, satu
bit per item, sehingga tiga kotak dengan yang pertama dan terakhir dicentang terbaca `0b101`. Sebuah
[Cluster](cluster.md), seperti halnya [RadioButtons](radio-buttons.md).

![Tiga kotak centang dalam kotak dialog, yang pertama dan terakhir dicentang, yang tengah campuran](../../en/widgets/shots/check-boxes.svg)

## Dalam markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Isi centangnya dari Python, sebagai angka: `dialog.options.value = 0b101`.

## Dalam Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Bacalah kembali per bit atau per keterangan:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` menampilkan kotak sebagai `[?]`, tidak hidup dan tidak mati: satu kotak dialog untuk beberapa hal yang
nilainya berbeda. Bit semacam itu mati di `value`. Satu tekanan menjadikannya hidup; bit di `tristate` dapat kembali
lagi ke `[?]`.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | Keterangan-keterangannya, masing-masing dengan huruf `~A~` opsional. |
| `value` | `0` | Kotak yang dicentang, bit *i* untuk item *i*. |
| `mixed` | `0` | Kotak yang ditampilkan `[?]`. |
| `tristate` | `0` | Kotak yang dapat dikembalikan ke `[?]` oleh satu tekanan. |
| `sel` | `0` | Item tempat papan ketik berada; memindahkannya tidak mencentang apa pun. |
| `enable_mask` | `-1` | Item yang dapat diubah, satu bit masing-masing; bit yang dikosongkan membuat item tampak kelabu. |
| `tooltips` | `[]` | Tooltip setiap item, sejalan dengan `items`. |
| `checked` | | Keterangan yang dicentang tanpa tanda `~` (hanya baca). |

Baris yang lebih banyak daripada yang muat dalam `height` berlanjut di kolom berikutnya. Tandanya mengikuti `--marks`
aplikasi (`[X]`, `[■]`...), atau properti gaya `look`.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down, Home, End | Berpindah antar-item |
| Left, Right | Kolom berikutnya, bila ada beberapa |
| Space | Mencentang atau menghapus centang item |
| Alt+huruf, huruf | Mencentang atau menghapus centang item yang keterangannya menandai huruf itu |

Klik mencentang item di bawah penunjuk.

## Lihat juga

- [`CheckBoxes` di referensi pustaka](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
