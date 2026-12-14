<!-- source: 54ae5f94b021 -->
# ColorSelector

Kisi empat kali empat berisi enam belas warna PC, salah satunya terpilih: `TColorSelector` milik Turbo Vision.
Pasangannya, `ColorDisplay`, menampilkan contoh teks dalam warna yang sedang dipilih. *Opsi > Warna* di Navigator
dibangun dari keduanya.

![Pemilih warna latar depan dan latar belakang dengan contoh teks dalam pasangan yang dipilih](../../en/widgets/shots/color-selector.svg)

## Dalam markup

`color` adalah indeks ke dalam `COLORS`, enam belas nama dalam urutan byte atribut. Sebuah `ColorDisplay` yang diikat
ke dua pemilih mengikuti keduanya saat berubah:

```nml
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label

#: Pick a pair of colours.
ColoursDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colours"

    Label:
        x: 2
        y: 2
        width: 12
        text: "~F~oreground"
        link: fore

    ColorSelector:
        id: fore
        x: 2
        y: 3
        width: 12
        height: 4
        color: 14

    Label:
        x: 18
        y: 2
        width: 12
        text: "~B~ackground"
        link: back

    ColorSelector:
        id: back
        x: 18
        y: 3
        width: 12
        height: 4
        color: 1

    ColorDisplay:
        x: 2
        y: 8
        width: 28
        height: 1
        sample: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]], bg=COLOR_NAMES[COLORS[max(0, back.color)]])
```

## Dalam Python

<!-- shot: 42x16 -->
```python
from navkit.reactive import bind
from navkit.style import Style
from navkit.stylesheet import COLOR_NAMES
from navml.widgets.dialog.color_selector import COLORS, ColorDisplay, ColorSelector
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Colours", modal_width=36, modal_height=14)
    fore = ColorSelector(parent=dialog, x=2, y=3, width=12, height=4, color=COLORS.index("yellow"))
    back = ColorSelector(parent=dialog, x=18, y=3, width=12, height=4, color=COLORS.index("blue"))
    Label(parent=dialog, x=2, y=2, width=12, text="~F~oreground", link=fore)
    Label(parent=dialog, x=18, y=2, width=12, text="~B~ackground", link=back)
    sample = ColorDisplay(parent=dialog, x=2, y=8, width=28, height=1)
    sample.sample = bind(lambda _: Style(fg=COLOR_NAMES[COLORS[max(0, fore.color)]],
                                          bg=COLOR_NAMES[COLORS[max(0, back.color)]]))
    return dialog
```

Sebuah pemilih berukuran dua belas kolom (empat sel masing-masing tiga) kali empat baris. `choose(index)` adalah apa
yang dilakukan tombol atau klik; `color` bernilai `-1` bila yang dipegang pemanggil bukan salah satu dari enam belas
warna itu, dan saat itu tidak ada sel yang ditandai.

## Properti

| Widget | Properti | Bawaan | Artinya |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeks warna terpilih dalam `COLORS`, atau `-1` jika tidak ada. |
| `ColorDisplay` | `sample` | `Style()` | Gaya yang dipakai untuk menggambar contoh. |
| `ColorDisplay` | `text` | `" Text "` | Yang ditampilkan, diulang di sepanjang tampilan (diterjemahkan). |

Warna digambar menurut nama, jadi `blue` adalah apa pun yang digambar terminal, atau palet yang disematkan, untuk biru.
Sebuah `ColorDisplay` tidak pernah mengambil papan ketik.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Left, Right | Warna sebelumnya atau berikutnya, berputar kembali |
| Up, Down | Satu baris ke atas atau ke bawah; melewati tepi ke kolom berikutnya, sehingga tombol yang ditahan melewati setiap warna |

Klik memilih sel di bawah penunjuk; mengarahkan penunjuk ke sebuah sel menampilkan nama warnanya.

## Lihat juga

- [`ColorSelector` di referensi pustaka](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Stylesheet](../06-stylesheets.md)
