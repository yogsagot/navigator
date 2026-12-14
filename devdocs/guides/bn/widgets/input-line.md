<!-- source: c5da391243bf -->
# InputLine

ক্যারেটসহ সম্পাদনযোগ্য লেখার একটি লাইন: Turbo Vision-এর `TInputLine`। সাধারণত এটি একটি ডায়ালগে থাকে, প্রায়ই একটি [Field](field.md)-এর ভেতরে, যা একটি ক্যাপশন ও একটি ইতিহাস বোতাম যোগ করে।

![একটি ডায়ালগে "readme.txt" ধরে রাখা একটি ইনপুট লাইন](../../en/widgets/shots/input-line.svg)

## মার্কআপে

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

`value`-এ প্রাথমিক মান দেওয়া হয়, কখনো বাইন্ড করা হয় না: উইজেটটি প্রতিটি কী চাপে এটি নিজে বসায়। শুরুর লেখা দিন Python থেকে (`dialog.new_name.value = "readme.txt"`) বা কনস্ট্রাক্টরের কীওয়ার্ড হিসেবে।

## Python-এ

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

লেখাটি `accept()` থেকে বা ডায়ালগ উত্তর দেওয়ার পরে পড়ুন: `name.value`।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `value` | `""` | লেখাটি। প্রাথমিক মান দেওয়া হয়, কখনো বাইন্ড করা হয় না। |
| `max_length` | `0` | এটি যত লম্বা লেখা নেয়; `0` মানে কোনো সীমা নেই। |
| `password` | `False` | প্রতিটি অক্ষর `*` হিসেবে দেখায় এবং এর কিছুই কপি করে না। |

## কী

| কী | কাজ |
|---|---|
| Left, Right, Home, End | ক্যারেট সরায়; Ctrl+Left/Right শব্দ ধরে; Shift সহ নির্বাচন করে |
| Backspace, Delete | একটি অক্ষর, বা নির্বাচিত অংশ মোছে |
| Ctrl+Insert, Ctrl+C | নির্বাচিত অংশ কপি করে |
| Shift+Insert, Ctrl+V | পেস্ট করে |
| Down | লাইনের ইতিহাস থাকলে তা নামায় |

একটি চাপ ক্যারেটকে পয়েন্টারের নিচে বসায়, টেনে নিলে নির্বাচন হয়, আর একটি ডাবল-ক্লিক একটি শব্দ নির্বাচন করে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
