<!-- source: 61af99a2ba22 -->
# VerticalLayout

চাইল্ডগুলো একটির নিচে আরেকটি, ওপর থেকে নিচে, প্রতিটি লেআউটের সমান চওড়া। লেআউট প্রতিটি চাইল্ডের উচ্চতা হিসাব করে, তাই এর চাইল্ডরা কোনো `y`, `height` বা `anchors` নেয় না: প্রতিটি স্টাইল হিন্ট `basis` ও `grow` দিয়ে জায়গা চায়। লেআউট নিজে কিছুই আঁকে না।

![লেবেলসহ ইনপুট লাইনের একটি কলাম, তার নিচে এক সারি বোতাম](../../en/widgets/shots/vertical-layout.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

খালি লেবেলটি ছাড়া প্রতিটি চাইল্ডের একটি স্থির basis এবং `grow: 0`; খালি লেবেলটি বাকি জায়গা নেয়: ডায়ালগটি আরও উঁচু করুন, বোতামগুলো নিচেই থাকবে। লেআউটের ভেতরে লেআউট রেখেই সারি ও কলাম দিয়ে একটি বক্স তৈরি হয়।

## Python-এ

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `spacing` | `0` | দৃশ্যমান দুটি চাইল্ডের মধ্যে ফাঁকা সারি। |
| `justify` | `"start"` | `start`, `center` বা `end`: কোনো চাইল্ড না বাড়লে এবং তারা কলামটি না ভরালে চাইল্ডগুলো কোথায় বসে। |

প্রতিটি চাইল্ড দুটি স্টাইল হিন্ট বহন করে, যা লেআউট পড়ে:

| হিন্ট | ডিফল্ট | বিবরণ |
|---|---|---|
| `basis` | `0` | চাইল্ড যত সারি চায়, সবার আগে, ক্রম অনুযায়ী দেওয়া হয়। |
| `grow` | `1` | প্রতিটি basis দেওয়ার পর যা বাকি থাকে তাতে এর ভার; `0` এটিকে এর basis-এই রাখে। |

লুকানো চাইল্ড কোনো জায়গা বা ফাঁক পায় না, তাই একটি লুকালে ফাঁকটি বুজে যায়। যে চাইল্ডের জন্য কোনো সারি বাকি থাকে না সেটিকে শূন্য সারিতে আটকে দেওয়া হয়, আগেরগুলোকে চেপে ছোট করা হয় না।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md#লেআউট)
