<!-- source: c47ab470ac06 -->
# DockLayout

Anak-anak yang ditambatkan ke tepi, dan apa pun yang tersisa di tengah diisi. Setiap anak menyatakan di mana dengan
petunjuk gaya `dock` dan seberapa tebal dengan `basis`-nya. Tata letak ini sendiri tidak menggambar apa-apa; di sini
ia memuat dua daftar dan dua baris teks dalam sebuah kotak dialog.

![Kotak dialog dengan satu baris ditambatkan di atas, satu di bawah, satu daftar di kiri dan satu daftar mengisi sisanya](../../en/widgets/shots/dock-layout.svg)

## Dalam markup

Petunjuk-petunjuk itu ditulis dalam blok `style:` milik anak. Anak-anak tepi memotong jalurnya dari sisa ruang
menurut urutan kemunculannya, sehingga `top` pertama adalah yang paling atas dan `left` sesudahnya dimulai di
bawahnya.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Dalam Python

Petunjuk yang sama diberikan dengan `merge_style`, berupa mapping atau string deklarasi:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Petunjuk, dibaca dari setiap anak

| Petunjuk | Bawaan | Artinya |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` atau `none`. |
| `basis` | `0` | Ketebalan anak terhadap tepinya: baris untuk `top` dan `bottom`, kolom untuk `left` dan `right`. |

- Setiap anak `fill` mendapat persegi panjang sisa **yang sama**, sehingga beberapa di antaranya menjadi lapisan, yang
  belakangan digambar di atas yang lebih awal; anak-anak ini ditempatkan setelah semua tepi, di mana pun letaknya di
  antara anak-anak.
- `none` membiarkan geometri anak apa adanya: untuk sesuatu yang melayang di atas yang lain.
- Anak yang tersembunyi tidak mendapat jalur, dan yang lain mengambil ruangnya.

Tata letak ini tidak memiliki properti sendiri.

## Lihat juga

- [`DockLayout` di referensi pustaka](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md#tata-letak)
