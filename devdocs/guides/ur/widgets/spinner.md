<!-- source: b45439e2b546 -->
# Spinner

ایک خانہ جو کام جاری رہنے تک گھومتا رہتا ہے: ایسے کام کے لیے جس کا اختتام بتایا نہ جا سکے، تاکہ *فائل پڑھی جا رہی ہے* کہنے والا باکس اٹکے ہوئے پروگرام جیسا نہ لگے۔ اسکرین پر رہنے تک یہ ہر `interval` ملی سیکنڈ بعد خود آگے بڑھتا ہے۔

![ایک فائل پڑھتا ہوا باکس، اس کے پیغام کے ساتھ ایک اسپنر گھومتا ہوا](../../en/widgets/shots/spinner.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python میں

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

یہ ماؤنٹ ہونے پر گھومنا شروع کرتا ہے اور ہٹائے جانے پر رک جاتا ہے: ہاتھ سے شروع یا بند کرنے کو کچھ نہیں۔ اسے ساکن کرنے کے لیے `interval` کو `0` کریں، یا کام ختم ہونے پر اسے چھپا دیں (`visible`)۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `interval` | `100` | فریموں کے درمیان ملی سیکنڈ؛ `0` یا اس سے کم اسے ساکن کر دیتا ہے۔ |
| `frame` | `0` | کون سا فریم دکھائی دے رہا ہے؛ یہ ہمیشہ بڑھتا رہتا ہے، خانہ اسے سیٹ کی لمبائی کے modulo دکھاتا ہے۔ |

| اسٹائل پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `frames` | `auto` | وہ حروف جن سے یہ گھومتا ہے: `auto` اور `dos` (`▌▀▐▄`)، `braille` (`⠋⠙⠹…`) یا `ascii`۔ |

اس کی اپنی ویلیوز بننے کے بعد دی جاتی ہیں (`spinner.interval = 0`)، کی ورڈز کے طور پر نہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) اس کام کے لیے جس کی لمبائی معلوم ہو
- [Timer](timer.md)، جو اسی گھڑی پر چلتا ہے
