<!-- source: ae6b7e0dd26f -->
# ButtonRow

ڈائیلاگ باکس کے اپنے بٹنوں کی قطار: ہر بٹن ایک ہی چوڑائی کا، دو خانوں کے فاصلے پر، درمیان میں۔ ایک [HorizontalLayout](horizontal-layout.md) جو وہ بٹن رکھتا ہے جنہیں ورنہ ڈائیلاگ باکس کو ہاتھ سے رکھنا پڑتا۔

![اپنے تین بٹنوں کی قطار والا ڈائیلاگ باکس: Replace، Skip اور Cancel](../../en/widgets/shots/button-row.svg)

## مارک اپ میں

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` ڈائیلاگ باکس کے اپنے OK اور Cancel ہٹا دیتا ہے؛ `buttons_row` ان کی جگہ یہ بٹن درج کرتا ہے، تاکہ یہ ٹیب ترتیب میں آخر میں آئیں، جیسے ڈائیلاگ باکس کے اپنے بٹن آتے۔

## Python میں

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## پراپرٹیز

| پراپرٹی | ڈیفالٹ | یہ کیا ہے |
|---|---|---|
| `button_width` | `11` | ہر بٹن کو ملنے والے خانے (نو چہرے اور نشانات کے، ایک سائے کا، ایک خالی جگہ کا)؛ `0` ہر بٹن کا سائز اس کے کیپشن سے طے کرتا ہے۔ |
| `spacing` | `2` | دو بٹنوں کے درمیان خانے۔ |
| `justify` | `"center"` | قطار کہاں کھڑی ہوتی ہے؛ کچھ نہیں پھیلتا، اس لیے بٹن درمیان میں رہتے ہیں۔ |

قطار دو سطر اونچی ہوتی ہے جب تک وہ کچھ اور نہ کہے۔ کسی چائلڈ کے اپنے `style:` میں اس کا `basis` (اور `grow`)، `button_width` پر غالب آتا ہے، اور ایک چھپا ہوا بٹن اپنی جگہ چھوڑ دیتا ہے تاکہ باقی درمیان میں رہیں۔

## یہ بھی دیکھیں

- [لائبریری حوالہ میں `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md)، [Dialog](dialog.md)، [HorizontalLayout](horizontal-layout.md)
- [ڈائیلاگ باکس اور کنٹرول](../09-dialogs-and-controls.md)
