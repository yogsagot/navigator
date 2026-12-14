<!-- source: 420e7b47ef62 -->
# StackLayout

ہر چائلڈ پورے رقبے پر، ایک دوسرے کے اوپر۔ چائلڈز کی ترتیب ہی ان کے تہہ در تہہ ہونے کی ترتیب ہے: پہلا سب سے پہلے ڈرا ہوتا ہے۔ یہ خود کچھ ڈرا نہیں کرتا۔ ایک وقت میں ایک تہہ دکھانے کے لیے باقیوں کی `visible` بائنڈ کریں؛ یہاں ریڈیو بٹن چنتے ہیں کہ اسٹیک کون سی فہرست دکھائے۔

![ایک ڈائیلاگ باکس جس میں ایک فہرست کے اوپر دو ریڈیو بٹن ہیں: اسٹیک وہ فہرست دکھاتا ہے جو پہلا بٹن چنتا ہے](../../en/widgets/shots/stack-layout.svg)

## مارک اپ میں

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

## Python میں

`visible: view.value == 0` جیسی مارک اپ کی سطر کمپائل ہو کر `bind` بنتی ہے:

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

چھپی ہوئی تہہ نہ ڈرا ہوتی ہے نہ ٹیب ترتیب میں آتی ہے، اس لیے کی بورڈ صرف دکھائی جانے والی تہہ تک ہی پہنچتا ہے۔

## پراپرٹیز

لے آؤٹ کی اپنی کوئی پراپرٹی نہیں، اور اس کے چائلڈز کے `basis` اور `grow` ہنٹس نظرانداز کیے جاتے ہیں: کسی تہہ کے پاس مانگنے کو کوئی حصہ نہیں ہوتا۔ ہر نظر آنے والے چائلڈ کو لے آؤٹ کا پورا مستطیل دیا جاتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)، جو ٹیبز کے پیچھے ایک وقت میں ایک صفحہ دکھاتا ہے
- [DockLayout](dock-layout.md)، [GridLayout](grid-layout.md)، [HorizontalLayout](horizontal-layout.md)
- [ری ایکٹو ویلیوز](../04-reactive.md)
