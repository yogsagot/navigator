<!-- source: c5561b764015 -->
# HorizontalLayout

چائلڈز ساتھ ساتھ، بائیں سے دائیں، ہر ایک لے آؤٹ جتنا اونچا۔ لے آؤٹ ہر چائلڈ کی چوڑائی خود طے کرتا ہے، اس لیے اس کے چائلڈز `x`، `width` یا `anchors` نہیں لیتے: ہر ایک اسٹائل ہنٹس `basis` اور `grow` سے جگہ مانگتا ہے۔ لے آؤٹ خود کچھ ڈرا نہیں کرتا۔

![تلاش کی ایک قطار: ایک لیبل، باقی جگہ لینے والی ان پٹ لائن، اور ایک بٹن](../../en/widgets/shots/horizontal-layout.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

ڈائیلاگ باکس کو کھینچ کر بڑا کریں تو صرف ان پٹ لائن بڑھتی ہے۔ جو چائلڈ کچھ نہیں کہتا اس کا `grow: 1` ہوتا ہے اور وہ بچی ہوئی جگہ اپنے ساتھیوں کے ساتھ برابر بانٹتا ہے۔ اسٹائل شیٹ کا ایک اصول یہ پوری کلاس کے لیے ایک ساتھ کہہ دیتا ہے: `Dialog Button { basis: 10; grow: 0 }`۔

ہر چائلڈ لے آؤٹ جتنا اونچا ہوتا ہے۔ قطار ایک لائن اونچی ہے، اس لیے بٹن `flat` ہے، کیونکہ بٹن کے سائے کو دوسری قطار چاہیے۔

## Python میں

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

پہلے سے بنے ہوئے ویجٹ پر `merge_style({"basis": 10, "grow": 0})` ہنٹس کو اس کے موجودہ اسٹائل میں شامل کرتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `spacing` | `0` | دو نظر آنے والے چائلڈز کے درمیان خالی سیل۔ |
| `justify` | `"start"` | `start`، `center` یا `end`: جب کوئی چائلڈ نہ بڑھے اور وہ قطار نہ بھریں تو چائلڈز کہاں بیٹھتے ہیں۔ |

ہر چائلڈ دو اسٹائل ہنٹس رکھتا ہے، جنہیں لے آؤٹ پڑھتا ہے:

| ہنٹ | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `basis` | `0` | وہ سیل جو چائلڈ مانگتا ہے، سب سے پہلے، ترتیب سے دیے جاتے ہیں۔ |
| `grow` | `1` | ہر basis دیے جانے کے بعد بچی جگہ میں اس کا وزن؛ `0` اسے اس کے basis پر رکھتا ہے۔ |

چھپے ہوئے چائلڈ کو نہ جگہ ملتی ہے نہ وقفہ۔ کسی چائلڈ کا اسٹائل بدلنا یا اسے چھپانا باقیوں کو دوبارہ ترتیب دیتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md)، [GridLayout](grid-layout.md)، [DockLayout](dock-layout.md)، [Field](field.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md#لے-آؤٹ)
