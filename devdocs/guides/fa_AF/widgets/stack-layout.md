<!-- source: 420e7b47ef62 -->
# StackLayout

هر فرزند روی تمام ناحیه، یکی بر روی دیگری. ترتیب فرزندان همان ترتیب روی هم قرار گرفتن آن‌هاست: نخستین، نخست رسم
می‌شود. خودش چیزی رسم نمی‌کند. با پیوند دادن `visible` لایه‌های دیگر، هر بار یک لایه را نشان دهید؛ این‌جا دکمه‌های
رادیویی برمی‌گزینند که پشته کدام فهرست را نشان دهد.

![کادر گفتگویی با دو دکمهٔ رادیویی بالای یک فهرست: پشته فهرستی را نشان می‌دهد که دکمهٔ نخست برمی‌گزیند](../../en/widgets/shots/stack-layout.svg)

## در نشانه‌گذاری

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

## در Python

`bind` همان چیزی است که سطری از نشانه‌گذاری مانند `visible: view.value == 0` به آن ترجمه می‌شود:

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

لایهٔ پنهان از رسم و از ترتیب Tab بیرون است، پس صفحه‌کلید تنها به لایهٔ نمایان می‌رسد.

## ویژگی‌ها

این چیدمان ویژگی‌ای از خودش ندارد، و راهنمایی‌های `basis` و `grow` فرزندانش نادیده گرفته می‌شوند: یک لایه سهمی برای
درخواست ندارد. به هر فرزند نمایان تمام مستطیل چیدمان داده می‌شود.

## همچنین ببینید

- [`StackLayout` در مرجع کتابخانه](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)، که هر بار یک صفحه را پشت زبانه‌ها نشان می‌دهد
- [DockLayout](dock-layout.md)، [GridLayout](grid-layout.md)، [HorizontalLayout](horizontal-layout.md)
- [مقدارهای واکنشی](../04-reactive.md)
