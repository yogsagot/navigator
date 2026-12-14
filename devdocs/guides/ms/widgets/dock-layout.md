<!-- source: c47ab470ac06 -->
# DockLayout

Anak-anak dilabuhkan pada tepi, dan apa sahaja yang tinggal di tengah diisi. Setiap anak menyatakan di mana dengan
petunjuk gaya `dock` miliknya dan setebal mana dengan `basis` miliknya. Ia sendiri tidak melukis apa-apa; di sini ia memegang dua
senarai dan dua baris teks dalam kotak dialog.

![Kotak dialog dengan satu baris dilabuhkan di atas, satu di bawah, satu senarai di kiri dan satu senarai mengisi selebihnya](../../en/widgets/shots/dock-layout.svg)

## Dalam penanda

Petunjuk-petunjuk itu diletakkan dalam blok `style:` anak. Anak-anak di tepi memotong jalur mereka daripada apa yang
tinggal mengikut urutan kedatangannya, jadi `top` yang pertama ialah yang paling atas dan `left` selepasnya bermula di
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

Petunjuk yang sama diberikan dengan `merge_style`, sama ada pemetaan atau rentetan deklarasi:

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

## Petunjuk, dibaca daripada setiap anak

| Petunjuk | Lalai | Maksudnya |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` atau `none`. |
| `basis` | `0` | Ketebalan anak itu terhadap tepinya: baris untuk `top` dan `bottom`, lajur untuk `left` dan `right`. |

- Setiap anak `fill` mendapat segi empat baki **yang sama**, jadi beberapa daripadanya menjadi lapisan, yang kemudian
  dilukis di atas yang terdahulu; ia diletakkan selepas setiap tepi, di mana pun kedudukannya antara anak-anak.
- `none` membiarkan geometri anak itu: untuk sesuatu yang terapung di atas selebihnya.
- Anak yang tersembunyi tidak mendapat jalur, dan yang lain mengambil ruangnya.

Susun atur ini tidak mempunyai sifatnya sendiri.

## Lihat juga

- [`DockLayout` dalam rujukan pustaka](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md#susun-atur)
