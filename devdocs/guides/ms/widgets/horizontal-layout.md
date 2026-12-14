<!-- source: c5561b764015 -->
# HorizontalLayout

Anak-anak bersebelahan, dari kiri ke kanan, setiap satu setinggi susun atur itu. Susun atur mengira lebar setiap anak, jadi anak-anaknya tidak menerima `x`, `width` atau `anchors`: setiap satu meminta ruang dengan petunjuk gaya `basis` dan `grow`. Susun atur tidak melukis apa-apa sendiri.

![Satu baris carian: label, baris input yang mengambil selebihnya, dan butang](../../en/widgets/shots/horizontal-layout.svg)

## Dalam penanda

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

Regangkan kotak dialog dan hanya baris input yang membesar. Anak yang tidak menyatakan apa-apa mempunyai `grow: 1` dan berkongsi baki ruang sama rata dengan adik-beradiknya. Peraturan helaian gaya menyatakannya untuk seluruh kelas sekali gus: `Dialog Button { basis: 10; grow: 0 }`.

Setiap anak setinggi susun atur itu. Baris itu setinggi satu, jadi butangnya `flat`, kerana bayang butang memerlukan baris kedua.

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

Pada widget yang sudah dibina, `merge_style({"basis": 10, "grow": 0})` menambah petunjuk itu kepada apa yang sudah ada padanya.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `spacing` | `0` | Sel kosong antara dua anak yang kelihatan. |
| `justify` | `"start"` | `start`, `center` atau `end`: tempat anak-anak duduk apabila tiada satu pun yang membesar dan mereka tidak memenuhi baris itu. |

Setiap anak membawa dua petunjuk gaya, yang dibaca oleh susun atur:

| Petunjuk | Lalai | Maksudnya |
|---|---|---|
| `basis` | `0` | Sel yang diminta oleh anak, diberikan dahulu, mengikut susunan. |
| `grow` | `1` | Pemberatnya dalam baki ruang setelah setiap `basis` diberikan; `0` mengekalkannya pada `basis`nya. |

Anak yang tersembunyi tidak mendapat ruang dan tiada jarak. Menggayakan semula atau menyembunyikan seorang anak menyusun semula yang lain.

## Lihat juga

- [`HorizontalLayout` dalam rujukan pustaka](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md#susun-atur)
