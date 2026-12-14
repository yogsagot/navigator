<!-- source: 5f9aca1879be -->
# TimeButton

وقت کی لائن کے ساتھ والا `▐↓▌`، اور وہ `TimePicker` جو یہ کھولتا ہے: ایک چھوٹا سا گھڑی کا ڈائل جس میں گھنٹے، منٹ اور سیکنڈ ساتھ ساتھ ہوتے ہیں اور ہر ایک کے اوپر اور نیچے ایک تیر۔ بٹن اپنی لائن کو `time_format` کے مطابق پڑھتا ہے، اسی وقت پر کھلتا ہے (یا ابھی کے وقت پر)، اور چنا گیا وقت اسی لکھاوٹ میں واپس لکھتا ہے۔ [TimeField](time-field.md) ایک کیپشن، ایک لائن اور یہ بٹن ایک ساتھ ہے۔

![ایک وقت کی لائن جس کا پکر 09:30:00 پر کھلا ہے](../../en/widgets/shots/time-button.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` اس لائن کا نام دیتا ہے جسے بٹن پڑھتا اور بھرتا ہے۔ لائن میں Alt+Down پکر کھولتی ہے، جیسے بٹن پر کلک کرتا ہے۔

## Python میں

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` کوڈ سے پکر کھولتا ہے؛ یہ `TimePicker` لوٹاتا ہے، یا جب لائن وقت نہ لے سکے تو `None`۔

## TimePicker

| `TimePicker` پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `values` | `(0, 0, 0)` | گھنٹے، منٹ اور سیکنڈ، ہمیشہ 24 گھنٹے والے۔ |
| `column` | `0` | کلیدیں ان میں سے کس کو آگے پیچھے کرتی ہیں: 0، 1 یا 2۔ |
| `seconds` | `True` | آیا سیکنڈ دکھائے اور بدلے جاتے ہیں۔ |
| `twelve` | `False` | آیا گھنٹہ 1 سے 12 تک دکھایا جاتا ہے، آخر میں `am`/`pm` کالم کے ساتھ۔ |

بٹن `seconds` اور `twelve` اپنے فارمیٹ سے سیٹ کرتا ہے: `%S` سیکنڈ دکھاتا ہے، `%p` `am`/`pm` کالم۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `link` | `None` | وہ لائن جسے بٹن پڑھتا اور بھرتا ہے۔ |
| `time_format` | `"%H:%M:%S"` | لائن وقت کیسے لکھتی ہے، `strftime` کی ہدایات میں۔ |

## کلیدیں

لائن میں:

| کلید | یہ کیا کرتی ہے |
|---|---|
| Alt+Down | پکر کھولتی ہے |
| Up, Down | کیریٹ کے نیچے والے حصے کے حساب سے وقت آگے یا پیچھے کرتی ہیں |

پکر میں:

| کلید | یہ کیا کرتی ہے |
|---|---|
| Left, Right, Tab, Shift+Tab | گھنٹے، منٹ یا سیکنڈ چنتی ہیں |
| Up, Down | چنے گئے کو ایک سے آگے یا پیچھے کرتی ہیں، آخر سے شروع پر واپس آتے ہوئے |
| PgUp, PgDn | اسے دس سے آگے یا پیچھے کرتی ہیں |
| دو ہندسے | اسے سیٹ کرتے ہیں، اور اگلے پر چلے جاتے ہیں |
| N | ابھی کا وقت |
| A, P | صبح یا سہ پہر، 12 گھنٹے والے ڈائل پر |
| Enter | چنتی ہے: وقت لائن میں چلا جاتا ہے |
| Esc | بند کرتی ہے، لائن کو ویسا ہی چھوڑتے ہوئے |

کسی عدد پر کلک اسے چنتا ہے، `▲` یا `▼` پر کلک اسے آگے پیچھے کرتا ہے، اور کسی عدد کے اوپر ماؤس کا پہیہ اسی کو بدلتا ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)، [DateButton](date-button.md)، [MaskedLine](masked-line.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
