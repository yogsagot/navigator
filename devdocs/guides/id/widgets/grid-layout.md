<!-- source: 579f523063ca -->
# GridLayout

Anak-anak dalam sel yang sama besar, selebar sejumlah kolom yang tetap, diisi baris demi baris. Ia sendiri tidak
menggambar apa pun: ia hanya menempatkan anak-anaknya, jadi di sini ia ditampilkan memegang papan tombol di dalam
kotak dialog.

![Kotak dialog dengan sembilan tombol dalam kisi tiga kali tiga](../../en/widgets/shots/grid-layout.svg)

## Dalam markup

Anak-anaknya tidak mengambil `x`, `y` atau ukuran: tata letak memberi masing-masing sebuah sel. Tata letak itu
sendiri ditempatkan seperti anak kotak dialog lainnya.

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

Anak yang ditambahkan belakangan (`keys.add(...)`) atau yang disembunyikan (`button.visible = False`) menata ulang
sisanya: anak yang tersembunyi tidak mendapat sel.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `columns` | `1` | Berapa sel dalam satu baris. Jumlah baris sebanyak yang dibutuhkan anak-anak yang terlihat. |
| `spacing` | `0` | Sel kosong di antara dua kolom, dan di antara dua baris. |

Setiap kolom sama lebarnya dan setiap baris sama tingginya; sel sisa pembagian diberikan kepada kolom dan baris
terakhir. Tidak ada rentang (span) dan tidak ada ukuran per kolom, dan petunjuk `basis` serta `grow` milik
anak-anaknya diabaikan.

## Lihat juga

- [`GridLayout` di referensi pustaka](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md#tata-letak)
