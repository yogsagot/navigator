<!-- source: ab11515117ab -->
# CheckBoxes

Satu lajur kotak hidup/mati yang bebas antara satu sama lain: `TCheckBoxes` Turbo Vision. `value`nya ialah satu nombor, satu bit bagi setiap item, jadi tiga kotak yang ditanda pada yang pertama dan terakhir dibaca sebagai `0b101`. Sebuah [Cluster](cluster.md), sama seperti [RadioButtons](radio-buttons.md).

![Tiga kotak semak dalam kotak dialog, yang pertama dan terakhir ditanda, yang tengah bercampur](../../en/widgets/shots/check-boxes.svg)

## Dalam penanda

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

Tetapkan tanda awal dari Python, sebagai nombor: `dialog.options.value = 0b101`.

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

Bacanya semula mengikut bit atau mengikut kapsyen:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` menunjukkan kotak sebagai `[?]`, tidak hidup dan tidak mati: satu kotak dialog untuk beberapa perkara yang tidak sepakat. Bit sedemikian adalah mati dalam `value`. Satu tekanan menjadikannya hidup; bit dalam `tristate` boleh kembali ke `[?]` semula.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | Kapsyen, masing-masing dengan huruf `~A~` pilihan. |
| `value` | `0` | Kotak yang ditanda, bit *i* untuk item *i*. |
| `mixed` | `0` | Kotak yang ditunjukkan sebagai `[?]`. |
| `tristate` | `0` | Kotak yang boleh dikembalikan ke `[?]` oleh satu tekanan. |
| `sel` | `0` | Item tempat papan kekunci berada; menggerakkannya tidak menanda apa-apa. |
| `enable_mask` | `-1` | Item yang boleh diubah, satu bit setiap satu; bit yang dikosongkan mengelabukan item itu. |
| `tooltips` | `[]` | Petua alat setiap item, seiring dengan `items`. |
| `checked` | | Kapsyen yang ditanda tanpa tanda `~` (baca sahaja). |

Baris yang lebih banyak daripada yang dapat dimuatkan oleh `height` diteruskan dalam lajur lain. Tandanya mengikut `--marks` aplikasi (`[X]`, `[■]`...), atau sifat gaya `look`.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down, Home, End | Bergerak antara item |
| Left, Right | Lajur seterusnya, apabila terdapat beberapa lajur |
| Space | Tanda atau nyahtanda item |
| Alt+huruf, huruf | Tanda atau nyahtanda item yang kapsyennya menandakan huruf itu |

Satu klik menanda item di bawah penuding.

## Lihat juga

- [`CheckBoxes` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
