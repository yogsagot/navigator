<!-- source: 150e2eb92d86 -->
# Spacer

খালি জায়গা: এমন একটি উইজেট যা তার এলাকা কেবল তার পটভূমি দিয়ে ভরায়, আর কিছু নয়। একটি লেআউটে এটি বাকি থাকা জায়গা নেয়, প্রতিবেশীদের দূরে ঠেলে দেয়। এখানে এটি এক সারি বোতামের মধ্যে *Help*-কে বাঁয়ে এবং *OK* ও *Cancel*-কে ডানে রাখে।

![একটি ডায়ালগ, যার বোতামগুলো আলাদা হয়ে দাঁড়িয়ে: বাঁয়ে Help, ডানে OK ও Cancel](../../en/widgets/shots/spacer.svg)

## মার্কআপে

বোতামগুলো তাদের প্রস্থ চায় (`basis`) এবং বাকি জায়গার কোনো ভাগ চায় না (`grow: 0`); স্পেসার কিছুই বলে না, তাই এটি বড় হয়।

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

## Python-এ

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

## প্রপার্টি

এর নিজস্ব কোনোটি নেই। এটি তার নির্ধারিত স্টাইলের পটভূমিতে আঁকা হয়, তাই একটি শিটের নিয়ম বা একটি `inline_style` একে রং দিতে পারে; একটি লেআউটে এটি যেকোনো চাইল্ডের মতো `basis` ও `grow` হিন্ট নেয় (অন্য কিছু না বললে `grow` হলো 1)।

`Spacer` কেবল Python-এ লেখা: `render` সহ একটি সাধারণ `Widget` সাবক্লাস, কোনো মার্কআপ অংশ নেই। এটি কেবল Python-এ লেখা একটি কম্পোনেন্টের সবচেয়ে ছোট উদাহরণ।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [কম্পোনেন্ট](../08-components.md)
