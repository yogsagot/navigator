<!-- source: 3fe14bd186e9 -->
# TabView

Halaman-halaman di sebalik sebaris tab, satu halaman ditunjukkan pada satu masa: kotak dialog yang memegang beberapa kumpulan tetapan. Setiap anak ialah halaman, dan tabnya berkapsyen `title` halaman itu. `TabPage` ialah halaman yang tidak lebih daripada itu: bekas bertajuk yang kawalannya mengekalkan id kotak dialog.

![Kotak dialog dengan tiga tab, halaman General ditunjukkan](../../en/widgets/shots/tab-view.svg)

## Dalam penanda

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

Baris pertama halaman ialah garis dasar tab: susun kawalannya bermula dari `y: 1` atau lebih rendah, seperti dalam kotak dialog yang baris pertamanya ialah bingkainya. Setiap id adalah milik kotak dialog tidak kira di halaman mana ia berada (`dialog.temp.value`).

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

Mana-mana widget boleh menjadi halaman: komponen sendiri dengan sifat `title` berfungsi sama baik seperti `TabPage`. Tukar halaman dengan `tabs.select(index)`, tidak sekali-kali dengan mengumpukkan `current`: `select` juga menyembunyikan yang lain dan memindahkan papan kekunci.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `current` | `0` | Indeks halaman yang ditunjukkan. Ubahnya dengan `select()`. |
| `side` | `"top"` | `top`: tab berkotak di atas halaman; `left`: lajur tab di sebelahnya; `simple`: kapsyen kosong di atas satu garisan. |
| `tooltips` | `[]` | Petua alat setiap tab, seiring dengan halaman. |
| `joins_frame` | `False` | Sama ada hujung jalur terletak pada bingkai induk, bertemu dengannya dalam bentuk T. |
| `TabPage.title` | `""` | Kapsyen pada tab halaman itu. |

Sifat gaya: `border` (`single`) untuk tab dan garis dasar; bahagian `::tab`, `::selected`, `::arrow` dan `::current`.

| Kaedah | Fungsinya |
|---|---|
| `select(index)` | Menunjukkan halaman *index* sahaja dan memberikannya papan kekunci |
| `pages` | Halaman-halaman, mengikut susunan tab |
| `page_of(widget)` | Halaman tempat sesuatu widget berada |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Halaman seterusnya atau sebelumnya, dari mana-mana pada halaman (juga Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Sama, melainkan kawalan yang memegang papan kekunci mengambilnya |
| Left, Right, Home, End | Dengan papan kekunci pada jalur: tab lain |
| Tab | Dari jalur ke dalam halaman, ke tempat papan kekunci berada kali terakhir di situ |

Jalur itu datang terakhir dalam susunan Tab kotak dialog, selepas butangnya. Klik pada tab memilihnya; tab yang tidak muat diskrol antara `←` dan `→`.

## Lihat juga

- [`TabView` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
