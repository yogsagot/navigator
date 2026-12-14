<!-- source: 150e2eb92d86 -->
# Spacer

خالی جگہ: ایک ویجٹ جو اپنے رقبے کو اپنے پس منظر سے بھرتا ہے اور کچھ نہیں۔ لے آؤٹ میں یہ باقی بچی جگہ لیتا ہے، اپنے پڑوسیوں کو ایک دوسرے سے دور دھکیلتا ہے۔ یہاں یہ بٹنوں کی قطار میں *Help* کو بائیں طرف اور *OK* اور *Cancel* کو دائیں طرف رکھتا ہے۔

![ایک ڈائیلاگ باکس جس کے بٹن الگ الگ کھڑے ہیں: Help بائیں طرف، OK اور Cancel دائیں طرف](../../en/widgets/shots/spacer.svg)

## مارک اپ میں

بٹن اپنی چوڑائی (`basis`) مانگتے ہیں اور باقی میں کوئی حصہ نہیں (`grow: 0`)؛ اسپیسر کچھ نہیں کہتا، اس لیے یہ پھیلتا ہے۔

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Python میں

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## پراپرٹیز

اس کی اپنی کوئی نہیں۔ یہ اپنے طے شدہ اسٹائل کے پس منظر میں ڈرا ہوتا ہے، اس لیے شیٹ کا کوئی اصول یا `inline_style` اسے رنگ دے سکتا ہے؛ لے آؤٹ میں یہ وہی `basis` اور `grow` ہنٹس لیتا ہے جو کوئی بھی چائلڈ لیتا ہے (`grow` کی ویلیو 1 ہے جب تک یہ کچھ اور نہ کہے)۔

`Spacer` صرف Python میں لکھا گیا ہے: ایک عام `Widget` سب کلاس جس میں `render` ہے، کوئی مارک اپ والا نصف نہیں۔ یہ ایسے کمپوننٹ کی سب سے چھوٹی مثال ہے جو صرف Python ہے۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md)، [VerticalLayout](vertical-layout.md)، [ButtonRow](button-row.md)
- [کمپوننٹس](../08-components.md)
