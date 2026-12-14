<!-- source: 579f523063ca -->
# GridLayout

Anak-anak dalam sel yang sama saiz, selebar bilangan lajur yang tetap, diisi baris demi baris. Ia sendiri tidak melukis apa-apa: ia hanya meletakkan anak-anaknya, maka di sini ia ditunjukkan memegang pad kekunci daripada butang dalam kotak dialog.

![Kotak dialog dengan sembilan butang dalam grid tiga kali tiga](../../en/widgets/shots/grid-layout.svg)

## Dalam penanda

Anak-anak tidak menerima `x`, `y` atau saiz: susun atur memberikan setiap satu sebuah sel. Susun atur itu sendiri diletakkan seperti mana-mana anak lain kotak dialog.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Dalam Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Anak yang ditambah kemudian (`keys.add(...)`) atau yang disembunyikan (`button.visible = False`) menyusun semula yang selebihnya: anak tersembunyi tidak mendapat sel.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `columns` | `1` | Berapa sel dalam satu baris. Bilangan baris sebanyak yang diperlukan oleh anak yang kelihatan. |
| `spacing` | `0` | Sel kosong antara dua lajur, dan antara dua baris. |

Setiap lajur sama lebar dengan yang lain dan setiap baris sama tinggi; sel yang berbaki daripada pembahagian diberikan kepada lajur dan baris terakhir. Tiada rentangan dan tiada saiz per lajur, dan petunjuk `basis` dan `grow` anak-anak diabaikan.

## Lihat juga

- [`GridLayout` dalam rujukan pustaka](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md#susun-atur)
