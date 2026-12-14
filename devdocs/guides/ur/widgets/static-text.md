<!-- source: ca0c83f4b971 -->
# StaticText

متن کا ایک بلاک جو لپٹتا ہے اور کبھی کی بورڈ نہیں لیتا: Turbo Vision کا `TStaticText`۔ ڈائیلاگ باکس کے اپنے الفاظ اسی میں جاتے ہیں۔ جو کیپشن کسی کنٹرول کا ہو اور اسے فوکس دے، وہ اس کے بجائے [Label](label.md) ہوتا ہے۔

![ڈائیلاگ باکس میں اسٹیٹک متن: ایک لپٹا ہوا پیراگراف اور ایک درمیان میں رکھی لائن](../../en/widgets/shots/static-text.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` ایک قطار اونچا ہوتا ہے جب تک کچھ اور نہ کہا جائے: لپٹے ہوئے متن کے لیے اسے `height` دیں۔

## Python میں

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

جو یہ کہتا ہے اسے `text` اسائن کر کے بدلیں؛ یہ دوبارہ ڈرا ہوتا ہے۔

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `text` | `""` | متن۔ اس میں نئی لائنیں اور ایک `~A~` حصہ ہو سکتا ہے، جو شارٹ کٹ کے رنگ میں ڈرا ہوتا ہے۔ |
| `align` | `"left"` | `left`، `center` یا `right`، ہر لائن کے لیے الگ۔ |
| `wrap` | `False` | ویجٹ سے لمبی لائن کو اگلی لائن پر توڑتا ہے؛ بند ہو تو لائن کاٹ دی جاتی ہے۔ |
| `links` | `False` | متن میں `http://` یا `https://` پتے کو ہائپر لنک کے طور پر لکھتا ہے جسے ٹرمینل کھول سکتا ہے۔ |

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md)، [Button](button.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
