<!-- source: 54ae5f94b021 -->
# ColorSelector

Grid empat kali empat bagi enam belas warna PC, salah satu daripadanya dipilih: `TColorSelector` Turbo Vision. Pasangannya, `ColorDisplay`, menunjukkan contoh teks dalam warna yang sedang dipilih. *Pilihan > Warna* dalam Navigator dibina daripada kedua-duanya.

![Pemilih warna latar depan dan latar belakang dengan contoh teks dalam pasangan yang dipilih](../../en/widgets/shots/color-selector.svg)

## Dalam penanda

`color` ialah indeks ke dalam `COLORS`, enam belas nama mengikut susunan bait atribut. `ColorDisplay` yang diikat kepada dua pemilih mengikut perubahan kedua-duanya:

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

Pemilih berukuran dua belas lajur (empat sel, setiap satu tiga lajur) kali empat baris. `choose(index)` ialah apa yang dilakukan oleh kekunci atau klik; `color` bernilai `-1` apabila apa yang dipegang oleh pemanggil bukan salah satu daripada enam belas warna itu, dan ketika itu tiada sel yang ditandakan.

## Sifat

| Widget | Sifat | Lalai | Maksudnya |
|---|---|---|---|
| `ColorSelector` | `color` | `-1` | Indeks warna yang dipilih dalam `COLORS`, atau `-1` jika tiada. |
| `ColorDisplay` | `sample` | `Style()` | Gaya yang digunakan untuk melukis contoh itu. |
| `ColorDisplay` | `text` | `" Text "` | Apa yang ditunjukkan, diulang merentasi paparan (diterjemahkan). |

Warna-warna dilukis mengikut nama, jadi `blue` ialah apa sahaja yang dilukis oleh terminal, atau palet yang dipinkan, bagi biru. `ColorDisplay` tidak pernah mengambil papan kekunci.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Left, Right | Warna sebelumnya atau seterusnya, berpusing semula ke hujung yang satu lagi |
| Up, Down | Satu baris ke atas atau ke bawah; melepasi tepi ke lajur seterusnya, jadi kekunci yang ditahan melalui setiap warna |

Klik memilih sel di bawah penuding; melayang di atas sel menunjukkan nama warnanya.

## Lihat juga

- [`ColorSelector` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/color_selector/color_selector.md#colorselector)
- [RadioButtons](radio-buttons.md), [Control](control.md)
- [Helaian gaya](../06-stylesheets.md)
