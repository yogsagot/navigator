<!-- source: ae6b7e0dd26f -->
# ButtonRow

ডায়ালগের নিজস্ব এক সারি বোতাম: প্রতিটি বোতাম একই প্রস্থের, দুই ঘর ফাঁকে, মাঝখানে বসানো। এটি একটি [HorizontalLayout](horizontal-layout.md), যা সেই বোতামগুলো বসায় যেগুলো নইলে ডায়ালগকে হাতে বসাতে হতো।

![নিজস্ব তিনটি বোতামের সারিসহ একটি ডায়ালগ: Replace, Skip ও Cancel](../../en/widgets/shots/button-row.svg)

## মার্কআপে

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

`buttons: "none"` ডায়ালগের নিজস্ব OK ও Cancel বাদ দেয়; `buttons_row` তাদের বদলে এই বোতামগুলোর তালিকা দেয়, তাই ডায়ালগের নিজস্ব বোতামের মতোই এরা ট্যাব ক্রমে সবার শেষে আসে।

## Python-এ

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

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `button_width` | `11` | প্রতিটি বোতাম কত ঘর পায় (নয়টি মুখ ও চিহ্নের, একটি ছায়ার, একটি ফাঁকা); `0` হলে প্রতিটির আকার তার ক্যাপশন অনুযায়ী হয়। |
| `spacing` | `2` | দুটি বোতামের মাঝে কত ঘর। |
| `justify` | `"center"` | সারিটি কোথায় দাঁড়ায়; কিছুই বড় হয় না, তাই বোতামগুলো মাঝখানেই থাকে। |

সারিটি দুই সারি উঁচু, যদি না অন্য কিছু বলা থাকে। একটি চাইল্ডের নিজের `style:`-এ থাকা `basis` (ও `grow`) `button_width`-এর ওপর প্রাধান্য পায়, আর একটি লুকানো বোতাম তার জায়গা ছেড়ে দেয়, যাতে বাকিগুলো মাঝখানে থাকে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
