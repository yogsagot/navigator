<!-- source: 420e7b47ef62 -->
# StackLayout

كل ابن يغطي المساحة كلها، واحد فوق الآخر. ترتيب الأبناء هو ترتيب تراكبهم: الأول يُرسم أولا. ولا يرسم هو نفسه شيئا. اعرض طبقة واحدة في كل مرة بربط `visible` الخاص بالأخريات؛ وهنا تختار أزرار الراديو أي قائمة يعرضها المكدّس.

![مربع حوار فيه زرا راديو فوق قائمة: يعرض المكدّس القائمة التي يختارها الزر الأول](../../en/widgets/shots/stack-layout.svg)

## في الترميز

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

## في Python

`bind` هو ما يُترجَم إليه سطر ترميز مثل `visible: view.value == 0`:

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

الطبقة المخفية خارج الرسم وخارج ترتيب Tab، فلا تصل لوحة المفاتيح إلا إلى الطبقة المعروضة.

## الخصائص

ليس للتخطيط خصائص خاصة به، وتُتجاهل تلميحات `basis` و`grow` لدى أبنائه: ليس للطبقة حصة تطلبها. كل ابن ظاهر يُعطى مستطيل التخطيط كله.

## انظر أيضا

- [`StackLayout` في مرجع المكتبة](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)، الذي يعرض صفحة واحدة في كل مرة خلف ألسنة
- [DockLayout](dock-layout.md)، [GridLayout](grid-layout.md)، [HorizontalLayout](horizontal-layout.md)
- [القيم التفاعلية](../04-reactive.md)
