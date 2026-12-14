<!-- source: b17231b80132 -->
# Label

ایک کیپشن جو اپنے ساتھ والے کنٹرول کا ہوتا ہے: Turbo Vision کا `TLabel`۔ اس کا نشان زد حرف، یا اس پر کلک، کی بورڈ کو اس کنٹرول میں لے جاتا ہے جس کا نام اس کا `link` دیتا ہے، اور جب تک کی بورڈ اس کنٹرول کے پاس ہو یہ روشن رہتا ہے۔

![ایک ڈائیلاگ باکس میں دو ان پٹ لائنوں کے ساتھ دو لیبل](../../en/widgets/shots/label.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` اسی دستاویز کا ایک `id` لیتا ہے۔ کیپشن اور اس کی لائن کا ساتھ ساتھ ہونا اتنا عام ہے کہ اس کا اپنا ویجٹ ہے: [Field](field.md)۔

## Python میں

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `text` | `""` | کیپشن، جس میں ایک `~A~` حصہ اس حرف کو نشان زد کرتا ہے جو اس تک پہنچاتا ہے۔ |
| `align` | `"left"` | `left`، `center` یا `right`۔ |
| `link` | `None` | وہ کنٹرول جس کا یہ کیپشن ہے؛ مارک اپ میں، اسی دستاویز کا ایک `id`۔ |

## کلیدیں

| کلید | یہ کیا کرتی ہے |
|---|---|
| Alt+حرف | کی بورڈ کو منسلک کنٹرول میں لے جاتی ہے، حرف وہ ہے جسے `~` نشان زد کرتا ہے |

لیبل پر کلک بھی یہی کرتا ہے۔ لیبل خود کبھی کی بورڈ نہیں لیتا۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)، [StaticText](static-text.md)، [InputLine](input-line.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
