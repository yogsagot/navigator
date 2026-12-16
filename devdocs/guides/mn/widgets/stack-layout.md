<!-- source: 420e7b47ef62 -->
# StackLayout

Хүүхэд бүр бүх талбайг эзэлж, нэг нь нөгөөгийнхөө дээр байрлана. Хүүхдүүдийн дараалал нь тэдгээрийн давхарлах
дараалал: эхнийх нь эхэлж зурагдана. Өөрөө юу ч зурдаггүй. Бусдынх нь `visible`-ийг холбож нэг удаад нэг давхаргыг
харуул; энд радио товчнууд стек аль жагсаалтыг харуулахыг сонгоно.

![Жагсаалтын дээр хоёр радио товчтой харилцах цонх: стек эхний товчийн сонгосон жагсаалтыг харуулна](../../en/widgets/shots/stack-layout.svg)

## Тэмдэглэгээнд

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

## Python-д

`bind` нь `visible: view.value == 0` гэх мэт тэмдэглэгээний мөрийн хөрвүүлэгддэг зүйл:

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

Нуугдсан давхарга зурагдахгүй, Tab-ын дараалалд ч орохгүй тул гар зөвхөн харагдаж буй давхаргад л хүрнэ.

## Шинж чанарууд

Байрлал өөрийн шинж чанаргүй бөгөөд хүүхдүүдийн `basis` ба `grow` заавар үл тоомсорлогдоно: давхарга хүсэх хувьгүй.
Харагдах хүүхэд бүрт байрлалын тэгш өнцөгтийг бүхэлд нь өгнө.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), табуудын ард нэг удаад нэг хуудас харуулдаг
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Реактив утгууд](../04-reactive.md)
