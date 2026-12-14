<!-- source: 420e7b47ef62 -->
# StackLayout

Har bir bola vidjet butun maydonni egallaydi, biri ikkinchisining ustida. Bola vidjetlar tartibi ularning qanday
ustma-ust qoʻyilishini belgilaydi: birinchisi birinchi chiziladi. Uning oʻzi hech narsa chizmaydi. Bir vaqtda bitta
qatlamni koʻrsatish uchun qolganlarining `visible` ini bogʻlang; bu yerda radio tugmalar stek qaysi roʻyxatni
koʻrsatishini tanlaydi.

![Roʻyxat ustida ikki radio tugmali muloqot oynasi: stek birinchi tugma tanlagan roʻyxatni koʻrsatadi](../../en/widgets/shots/stack-layout.svg)

## Belgilashda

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

## Python da

`bind` -- `visible: view.value == 0` kabi belgilash qatori kompilyatsiya qilinadigan narsa:

<!-- shot: 46x16 -->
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

Yashirin qatlam chizishdan ham, Tab tartibidan ham chiqadi, shuning uchun klaviatura faqat koʻrsatilgan qatlamga
yetadi.

## Xususiyatlar

Joylashuvning oʻz xususiyatlari yoʻq, bola vidjetlarining `basis` va `grow` maslahatlari esa eʼtiborga olinmaydi:
qatlam soʻraydigan ulush yoʻq. Har bir koʻrinadigan bola vidjetga joylashuvning butun toʻrtburchagi beriladi.

## Shuningdek qarang

- [`StackLayout` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), u bir vaqtda varaqlar ortidagi bitta sahifani koʻrsatadi
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktiv qiymatlar](../04-reactive.md)
