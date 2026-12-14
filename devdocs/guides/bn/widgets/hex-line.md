<!-- source: 3ba862d1356b -->
# HexLine

অন্য একটি লাইনের লেখার বাইটগুলো হেক্স জোড়া হিসেবে, হেক্সে সম্পাদনা করা: DOS Navigator-এর `THexLine`, যা দর্শকের *খুঁজুন* বক্স *খুঁজুন* ঘরের নিচে বসায়। এর `link` যে [InputLine](input-line.md)-এর নাম দেয়, এটি সেটির লেখা দেখায় ও সম্পাদনা করে; যেকোনো একটিতে টাইপ করলে দুটিই বদলায়।

![একটি ডায়ালগ, যাতে একটি লেখার লাইন এবং তার নিচে সেই একই লেখা হেক্স বাইট হিসেবে](../../en/widgets/shots/hex-line.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Python-এ

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` বাইটগুলো রাখে। এগুলো `encoding`-এ লেখাটি, কিন্তু একটি হেক্স সম্পাদনা এমন বাইট বানাতে পারে যা সেই এনকোডিংয়ে কোনো লেখা নয় (UTF-8-এ `FF`): `data` সেগুলো রেখে দেয়, আর লেখার লাইন যা ডিকোড হয় না তার জায়গায় `U+FFFD` দেখায়। যখন বাইটগুলোই আপনার দরকার, তখন লেখা নয়, `data` পড়ুন।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `link` | `None` | যে `InputLine`-এর লেখা এটি দেখায়; মার্কআপে, একই ডকুমেন্টের একটি `id`। |
| `encoding` | `"utf-8"` | লেখাটি বাইটে কোন এনকোডিংয়ে। |
| `data` | `b""` | বাইটগুলো, প্রতিটি সম্পাদনায় পুরোটা বদলে দেওয়া হয়। |
| `cursor` | `0` | কার্সর যে বাইটে আছে। |
| `low` | `False` | কার্সর বাইটের নিচের নিবলে আছে কি না। |

## কী

| কী | কাজ |
|---|---|
| `0`-`9`, `A`-`F` | ওপরের নিবল সেট করে, তারপর নিচেরটি, তারপর এগোয়; শেষের পরে আগে একটি `00` বাইট যোগ হয় |
| Left, Right | এক নিবল সরায় |
| Backspace | আগের বাইটটি মোছে (নিচের নিবলে থাকলে কার্সরের নিচেরটি) |
| Delete | কার্সরের নিচের বাইটটি মোছে |
| Up | আগের কন্ট্রোল, Shift+Tab-এর মতো |

অন্য যেকোনো ছাপার যোগ্য কী গিলে ফেলা হয়। Tab, Enter ও Esc ডায়ালগের। দুটি কার্সর একে অপরকে অনুসরণ করে, এবং আয়নার মতো উল্টানো স্ক্রিনেও লাইনটি বাঁ থেকে ডানে থাকে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `HexLine`](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
