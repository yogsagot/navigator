<!-- source: 420e7b47ef62 -->
# StackLayout

Setiap anak menutupi seluruh area, satu di atas yang lain. Urutan anak-anaknya adalah cara mereka bertumpuk: yang
pertama digambar lebih dulu. Ia sendiri tidak menggambar apa pun. Tampilkan satu lapisan setiap kali dengan mengikat
`visible` milik lapisan lainnya; di sini tombol radio memilih daftar mana yang ditampilkan tumpukan.

![Kotak dialog dengan dua tombol radio di atas sebuah daftar: tumpukan menampilkan daftar yang dipilih tombol pertama](../../en/widgets/shots/stack-layout.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Dalam Python

`bind` adalah hasil kompilasi baris markup seperti `visible: view.value == 0`:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Lapisan yang tersembunyi berada di luar penggambaran dan di luar urutan tab, sehingga papan ketik hanya pernah
mencapai lapisan yang ditampilkan.

## Properti

Tata letak ini tidak memiliki properti sendiri, dan petunjuk `basis` dan `grow` milik anak-anaknya diabaikan: sebuah
lapisan tidak meminta bagian. Setiap anak yang terlihat diberi seluruh persegi panjang tata letak.

## Lihat juga

- [`StackLayout` di referensi pustaka](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), yang menampilkan satu halaman setiap kali di balik tab
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Nilai reaktif](../04-reactive.md)
