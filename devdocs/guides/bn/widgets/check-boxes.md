<!-- source: ab11515117ab -->
# CheckBoxes

পরস্পর থেকে স্বাধীন চালু/বন্ধ বক্সের একটি কলাম: Turbo Vision-এর `TCheckBoxes`। এর `value` একটিমাত্র সংখ্যা, প্রতিটি আইটেমের জন্য একটি বিট, তাই তিনটি বক্সের প্রথম ও শেষটিতে টিক থাকলে মান হয় `0b101`। এটি একটি [Cluster](cluster.md), যেমন [RadioButtons](radio-buttons.md)।

![একটি ডায়ালগে তিনটি চেক বক্স, প্রথম ও শেষটিতে টিক, মাঝেরটি মিশ্র](../../en/widgets/shots/check-boxes.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Python থেকে টিকগুলো একটি সংখ্যা হিসেবে আগে থেকে বসিয়ে দিন: `dialog.options.value = 0b101`।

## Python-এ

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

বিট ধরে অথবা ক্যাপশন ধরে এটি আবার পড়ুন:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` একটি বক্সকে `[?]` হিসেবে দেখায়, চালুও নয় বন্ধও নয়: এমন একটি ডায়ালগ যা একাধিক জিনিসের ওপর কাজ করে এবং সেগুলো একমত নয়। এমন বিট `value`-তে বন্ধ থাকে। একবার চাপলে এটি চালু হয়; `tristate`-এ থাকা একটি বিট আবার `[?]`-তে ফিরে আসতে পারে।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `items` | `[]` | ক্যাপশনগুলো, প্রতিটিতে ঐচ্ছিক একটি `~A~` অক্ষর। |
| `value` | `0` | টিক দেওয়া বক্সগুলো, আইটেম *i*-এর জন্য বিট *i*। |
| `mixed` | `0` | যে বক্সগুলো `[?]` হিসেবে দেখানো হয়। |
| `tristate` | `0` | যে বক্সগুলোকে একটি চাপ আবার `[?]`-তে ফিরিয়ে আনতে পারে। |
| `sel` | `0` | কীবোর্ড যে আইটেমে আছে; এটি সরালে কোনো টিক পড়ে না। |
| `enable_mask` | `-1` | যে আইটেমগুলো বদলানো যায়, প্রতিটির একটি বিট; বিট মুছে দিলে আইটেমটি ধূসর হয়ে যায়। |
| `tooltips` | `[]` | প্রতিটি আইটেমের টুলটিপ, `items`-এর সঙ্গে মিলিয়ে। |
| `checked` | | টিক দেওয়া ক্যাপশনগুলো, `~` চিহ্ন ছাড়া (শুধু পড়ার জন্য)। |

`height`-এ যত সারি ধরে তার বেশি হলে বাকিগুলো আরেকটি কলামে চলে যায়। চিহ্নগুলো অ্যাপ্লিকেশনের `--marks` অনুসরণ করে (`[X]`, `[■]`...), অথবা স্টাইল প্রপার্টি `look`।

## কী

| কী | কাজ |
|---|---|
| Up, Down, Home, End | আইটেমগুলোর মধ্যে চলাচল |
| Left, Right | পরের কলাম, যখন একাধিক কলাম থাকে |
| Space | আইটেমে টিক দেওয়া বা টিক তোলা |
| Alt+অক্ষর, অক্ষর | যে আইটেমের ক্যাপশনে অক্ষরটি চিহ্নিত, তাতে টিক দেওয়া বা টিক তোলা |

ক্লিক করলে পয়েন্টারের নিচের আইটেমে টিক পড়ে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
