<!-- source: ae6b7e0dd26f -->
# ButtonRow

Baris tombol milik kotak dialog sendiri: setiap tombol selebar yang sama, berjarak dua sel, di tengah. Sebuah
[HorizontalLayout](horizontal-layout.md) yang menempatkan tombol-tombol yang jika tidak harus ditempatkan sendiri oleh
kotak dialog.

![Kotak dialog dengan baris tiga tombolnya sendiri: Replace, Skip dan Cancel](../../en/widgets/shots/button-row.svg)

## Dalam markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` membuang OK dan Batal milik kotak dialog; `buttons_row` mendaftarkan tombol-tombol ini sebagai
gantinya, sehingga tombol-tombol ini datang terakhir dalam urutan tab, seperti tombol milik kotak dialog sendiri.

## Dalam Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `button_width` | `11` | Jumlah sel yang didapat setiap tombol (sembilan untuk muka dan penanda, satu untuk bayangan, satu untuk ruang kosong); `0` mengukur setiap tombol menurut keterangannya. |
| `spacing` | `2` | Jumlah sel di antara dua tombol. |
| `justify` | `"center"` | Letak baris itu; tidak ada yang membesar, sehingga tombol-tombol tetap di tengah. |

Baris ini setinggi dua baris kecuali dinyatakan lain. `basis` (dan `grow`) milik anak sendiri dalam `style:`-nya
mengalahkan `button_width`, dan tombol yang tersembunyi melepaskan tempatnya sehingga sisanya tetap di tengah.

## Lihat juga

- [`ButtonRow` di referensi pustaka](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
