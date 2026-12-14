<!-- source: 3fe14bd186e9 -->
# TabView

Halaman-halaman di balik sederet tab, satu halaman ditampilkan pada satu waktu: kotak dialog yang memuat beberapa
kelompok pengaturan. Setiap anak adalah sebuah halaman, dan tabnya diberi keterangan dengan `title` halaman itu.
`TabPage` adalah halaman yang tidak lebih dari itu: wadah berjudul yang kontrol-kontrolnya mempertahankan id kotak
dialog.

![Kotak dialog dengan tiga tab, halaman General ditampilkan](../../en/widgets/shots/tab-view.svg)

## Dalam markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Baris pertama sebuah halaman adalah garis dasar tab-tab: tata kontrol-kontrolnya mulai dari `y: 1` atau lebih bawah,
seperti dalam kotak dialog yang baris pertamanya adalah bingkainya. Setiap id adalah milik kotak dialog, di halaman
mana pun ia berada (`dialog.temp.value`).

## Dalam Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Widget apa pun dapat menjadi halaman: komponen tersendiri dengan properti `title` berfungsi sama baiknya dengan
`TabPage`. Ganti halaman dengan `tabs.select(index)`, jangan pernah dengan memberi nilai pada `current`: `select`
juga menyembunyikan halaman lain dan memindahkan keyboard.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `current` | `0` | Indeks halaman yang ditampilkan. Ubah dengan `select()`. |
| `side` | `"top"` | `top`: tab berkotak di atas halaman; `left`: satu kolom tab di sampingnya; `simple`: keterangan polos di atas sebuah garis. |
| `tooltips` | `[]` | Tooltip setiap tab, seiring dengan halaman-halamannya. |
| `joins_frame` | `False` | Apakah ujung-ujung strip terletak pada bingkai induk, bertemu dengannya dalam sambungan T. |
| `TabPage.title` | `""` | Keterangan pada tab halaman itu. |

Properti gaya: `border` (`single`) untuk tab dan garis dasar; bagian `::tab`, `::selected`, `::arrow` dan
`::current`.

| Metode | Fungsinya |
|---|---|
| `select(index)` | Menampilkan hanya halaman *index* dan memberinya keyboard |
| `pages` | Halaman-halaman, dalam urutan tab |
| `page_of(widget)` | Halaman tempat sebuah widget berada |

## Tombol

| Tombol | Fungsinya |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Halaman berikutnya atau sebelumnya, dari mana pun di sebuah halaman (juga Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Sama, kecuali kontrol yang memegang keyboard memakainya |
| Left, Right, Home, End | Dengan keyboard pada strip: tab lain |
| Tab | Dari strip ke dalam halaman, ke tempat keyboard terakhir berada di sana |

Strip berada paling akhir dalam urutan Tab kotak dialog, setelah tombol-tombolnya. Klik pada sebuah tab memilihnya;
tab yang tidak muat digulir di antara `←` dan `→`.

## Lihat juga

- [`TabView` di referensi pustaka](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` di referensi pustaka](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
