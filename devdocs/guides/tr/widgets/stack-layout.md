<!-- source: 420e7b47ef62 -->
# StackLayout

Her alt öğe bütün alanı kaplar, biri ötekinin üstünde. Alt öğelerin sırası nasıl üst üste bindiklerini belirler: ilki önce çizilir. Kendisi hiçbir şey çizmez. Ötekilerin `visible`'ını bağlayarak her seferinde tek bir katman gösterin; burada seçenek düğmeleri yığının hangi listeyi gösterdiğini seçer.

![Bir listenin üzerinde iki seçenek düğmesi bulunan bir iletişim kutusu: yığın, ilk düğmenin seçtiği listeyi gösteriyor](../../en/widgets/shots/stack-layout.svg)

## İşaretleme dilinde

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

## Python'da

`bind`, `visible: view.value == 0` gibi bir işaretleme satırının derlendiği şeydir:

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

Gizli bir katman çizimin ve sekme sırasının dışındadır; bu yüzden klavye yalnızca gösterilene ulaşır.

## Özellikler

Yerleşimin kendine ait özelliği yoktur ve alt öğelerinin `basis` ve `grow` ipuçları yok sayılır: bir katmanın isteyecek bir payı yoktur. Görünür her alt öğeye yerleşimin bütün dikdörtgeni verilir.

## Ayrıca bakınız

- [`StackLayout`, kütüphane başvurusunda](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), sekmelerin ardında her seferinde bir sayfa gösterir
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Reaktif değerler](../04-reactive.md)
