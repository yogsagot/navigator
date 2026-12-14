<!-- source: 61af99a2ba22 -->
# VerticalLayout

چائلڈز ایک دوسرے کے نیچے، اوپر سے نیچے، ہر ایک لے آؤٹ جتنا چوڑا۔ لے آؤٹ ہر چائلڈ کی اونچائی خود طے کرتا ہے، اس لیے اس کے چائلڈز `y`، `height` یا `anchors` نہیں لیتے: ہر ایک اسٹائل ہنٹس `basis` اور `grow` سے جگہ مانگتا ہے۔ لے آؤٹ خود کچھ ڈرا نہیں کرتا۔

![لیبل والی ان پٹ لائنوں کا ایک کالم، جس کے نیچے بٹنوں کی ایک قطار ہے](../../en/widgets/shots/vertical-layout.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

خالی لیبل کے سوا ہر چائلڈ کا basis مقرر ہے اور `grow: 0` ہے، اور خالی لیبل بچی ہوئی جگہ لیتا ہے: ڈائیلاگ باکس کو اونچا کریں تو بٹن نیچے ہی رہتے ہیں۔ لے آؤٹ کے اندر لے آؤٹ ہی وہ طریقہ ہے جس سے قطاروں اور کالموں سے ایک باکس بنایا جاتا ہے۔

## Python میں

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `spacing` | `0` | دو نظر آنے والے چائلڈز کے درمیان خالی قطاریں۔ |
| `justify` | `"start"` | `start`، `center` یا `end`: جب کوئی چائلڈ نہ بڑھے اور وہ کالم نہ بھریں تو چائلڈز کہاں بیٹھتے ہیں۔ |

ہر چائلڈ دو اسٹائل ہنٹس رکھتا ہے، جنہیں لے آؤٹ پڑھتا ہے:

| ہنٹ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `basis` | `0` | وہ قطاریں جو چائلڈ مانگتا ہے، سب سے پہلے، ترتیب سے دی جاتی ہیں۔ |
| `grow` | `1` | ہر basis دیے جانے کے بعد بچی جگہ میں اس کا وزن؛ `0` اسے اس کے basis پر رکھتا ہے۔ |

چھپے ہوئے چائلڈ کو نہ جگہ ملتی ہے نہ وقفہ، اس لیے کسی کو چھپانے سے خلا بند ہو جاتا ہے۔ جس چائلڈ کے لیے کوئی قطار نہ بچے اسے صفر پر روک دیا جاتا ہے، بجائے اس کے کہ وہ اپنے سے پہلے والوں کو دبائے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [StackLayout](stack-layout.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md#لے-آؤٹ)
