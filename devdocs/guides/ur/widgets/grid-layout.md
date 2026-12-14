<!-- source: 579f523063ca -->
# GridLayout

برابر خانوں میں چائلڈز، کالموں کی ایک مقررہ تعداد چوڑائی میں، قطار در قطار بھرے جاتے ہیں۔ یہ خود کچھ ڈرا نہیں کرتا: یہ صرف اپنے چائلڈز کو جگہ دیتا ہے، اس لیے یہاں اسے ایک ڈائیلاگ باکس میں بٹنوں کا کی پیڈ تھامے دکھایا گیا ہے۔

![ایک ڈائیلاگ باکس جس میں نو بٹن تین ضرب تین کی گرڈ میں ہیں](../../en/widgets/shots/grid-layout.svg)

## مارک اپ میں

چائلڈز کوئی `x`، `y` یا سائز نہیں لیتے: لے آؤٹ ہر ایک کو ایک خانہ دیتا ہے۔ لے آؤٹ خود ڈائیلاگ باکس کے کسی بھی دوسرے چائلڈ کی طرح رکھا جاتا ہے۔

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python میں

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

بعد میں شامل کیا گیا چائلڈ (`keys.add(...)`) یا چھپایا گیا (`button.visible = False`) باقیوں کو دوبارہ ترتیب دیتا ہے: چھپے ہوئے چائلڈ کو کوئی خانہ نہیں ملتا۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `columns` | `1` | ایک قطار میں کتنے خانے۔ قطاریں اتنی ہوتی ہیں جتنی نظر آنے والے چائلڈز کو درکار ہوں۔ |
| `spacing` | `0` | دو کالموں کے درمیان، اور دو قطاروں کے درمیان خالی اسکرین خانے (cells)۔ |

ہر کالم باقی ہر کالم جتنا چوڑا اور ہر قطار باقی ہر قطار جتنی اونچی ہوتی ہے؛ تقسیم سے بچ جانے والے اسکرین خانے آخری کالموں اور قطاروں کو ملتے ہیں۔ کوئی span نہیں اور نہ ہی ہر کالم کا الگ سائز، اور چائلڈز کے `basis` اور `grow` ہنٹس نظر انداز کیے جاتے ہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md#لے-آؤٹ)
