<!-- source: c5da391243bf -->
# InputLine

کیریٹ (caret) والی قابلِ ترمیم متن کی ایک لائن: Turbo Vision کا `TInputLine`۔ عموماً یہ کسی ڈائیلاگ باکس میں ہوتی ہے، اکثر کسی [Field](field.md) کے اندر، جو کیپشن اور ہسٹری بٹن جوڑتا ہے۔

![ایک ڈائیلاگ باکس میں ان پٹ لائن، جس میں "readme.txt" ہے](../../en/widgets/shots/input-line.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` کو ابتدائی ویلیو دی جاتی ہے، کبھی بائنڈ نہیں کی جاتی: ویجٹ ہر کی اسٹروک پر اسے اسائن کرتا ہے۔ ابتدائی متن Python سے دیں (`dialog.new_name.value = "readme.txt"`) یا کنسٹرکٹر کی ورڈ کے طور پر۔

## Python میں

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

متن `accept()` سے یا ڈائیلاگ باکس کے جواب دینے کے بعد واپس پڑھیں: `name.value`۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `value` | `""` | متن۔ ابتدائی ویلیو دی جاتی ہے، کبھی بائنڈ نہیں کی جاتی۔ |
| `max_length` | `0` | سب سے لمبا متن جو یہ قبول کرتی ہے؛ کوئی حد نہ ہو تو `0`۔ |
| `password` | `False` | ہر حرف کو `*` دکھاتی ہے اور اس میں سے کچھ کاپی نہیں کرتی۔ |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Left، Right، Home، End | کیریٹ کو حرکت دیتی ہیں؛ Ctrl+Left/Right لفظ بہ لفظ؛ Shift کے ساتھ منتخب کرتی ہیں |
| Backspace، Delete | ایک حرف، یا انتخاب، مٹاتی ہیں |
| Ctrl+Insert، Ctrl+C | انتخاب کاپی کرتی ہیں |
| Shift+Insert، Ctrl+V | پیسٹ کرتی ہیں |
| Down | ہسٹری کھولتی ہے، جب لائن کی ہسٹری ہو |

دبانے سے کیریٹ پوائنٹر کے نیچے آ جاتا ہے، گھسیٹنے سے انتخاب ہوتا ہے اور ڈبل کلک ایک لفظ منتخب کرتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md)، [MaskedLine](masked-line.md)، [HexLine](hex-line.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
