<!-- source: 420e7b47ef62 -->
# StackLayout

Setiap anak meliputi seluruh kawasan, satu di atas yang lain. Tertib anak-anak ialah cara mereka ditindan: yang pertama dilukis dahulu. Ia sendiri tidak melukis apa-apa. Tunjukkan satu lapisan pada satu masa dengan mengikat `visible` lapisan-lapisan lain; di sini butang radio memilih senarai mana yang ditunjukkan oleh tindanan itu.

![Kotak dialog dengan dua butang radio di atas sebuah senarai: tindanan menunjukkan senarai yang dipilih oleh butang pertama](../../en/widgets/shots/stack-layout.svg)

## Dalam penanda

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

`bind` ialah hasil kompilasi baris penanda seperti `visible: view.value == 0`:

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

Lapisan yang tersembunyi berada di luar lukisan dan di luar tertib tab, jadi papan kekunci hanya sampai ke lapisan yang ditunjukkan.

## Sifat

Susun atur ini tidak mempunyai sifat sendiri, dan petunjuk `basis` serta `grow` anak-anaknya diabaikan: sesuatu lapisan tidak mempunyai bahagian untuk diminta. Setiap anak yang kelihatan diberikan seluruh segi empat susun atur itu.

## Lihat juga

- [`StackLayout` dalam rujukan pustaka](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), yang menunjukkan satu halaman pada satu masa di sebalik tab
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Nilai reaktif](../04-reactive.md)
