<!-- source: c5561b764015 -->
# HorizontalLayout

Anak-anak berdampingan, dari kiri ke kanan, masing-masing setinggi tata letaknya. Tata letak menghitung lebar setiap
anak, sehingga anak-anaknya tidak diberi `x`, `width` atau `anchors`: masing-masing meminta ruang dengan petunjuk gaya
`basis` dan `grow`. Tata letak tidak menggambar apa pun sendiri.

![Baris pencarian: sebuah label, baris masukan yang mengambil sisanya, dan sebuah tombol](../../en/widgets/shots/horizontal-layout.svg)

## Dalam markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Regangkan kotak dialognya, dan hanya baris masukan yang bertambah lebar. Anak yang tidak menyatakan apa-apa memiliki
`grow: 1` dan berbagi sisa ruang secara merata dengan saudara-saudaranya. Aturan stylesheet menyatakannya untuk satu
kelas sekaligus: `Dialog Button { basis: 10; grow: 0 }`.

Setiap anak setinggi tata letaknya. Barisnya setinggi satu, sehingga tombolnya `flat`, karena bayangan tombol
memerlukan baris kedua.

## Dalam Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Pada widget yang sudah dibangun, `merge_style({"basis": 10, "grow": 0})` menambahkan petunjuk itu pada yang sudah
dimilikinya.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `spacing` | `0` | Sel kosong di antara dua anak yang tampak. |
| `justify` | `"start"` | `start`, `center` atau `end`: letak anak-anak ketika tidak satu pun dari mereka bertambah dan mereka tidak mengisi baris. |

Setiap anak membawa dua petunjuk gaya, yang dibaca oleh tata letak:

| Petunjuk | Bawaan | Artinya |
|---|---|---|
| `basis` | `0` | Jumlah sel yang diminta anak itu, diberikan lebih dulu, menurut urutan. |
| `grow` | `1` | Bobotnya dalam sisa ruang setelah setiap basis diberikan; `0` menahannya pada basisnya. |

Anak yang tersembunyi tidak mendapat ruang maupun jarak. Mengubah gaya atau menyembunyikan seorang anak menata ulang
yang lainnya.

## Lihat juga

- [`HorizontalLayout` di referensi pustaka](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md#tata-letak)
