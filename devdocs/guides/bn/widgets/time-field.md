<!-- source: 2238d4e7a151 -->
# TimeField

একটি ক্যাপশন, সময় ধরে রাখা একটি লাইন এবং `▐↓▌` বোতাম, যা সময় বাছার জন্য একটি ঘড়ির মুখ নামায়: এমন একটি [Field](field.md), যার ইতিহাসের বোতাম একটি [TimeButton](time-button.md)। লাইনটি একটি [MaskedLine](masked-line.md), যার অঙ্কগুলো থাকে `time_format` যেখানে দেয় সেখানে।

![একটি ডায়ালগে 09:30:00 ধরে রাখা একটি সময়ের ফিল্ড](../../en/widgets/shots/time-field.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

একটি [DateField](date-field.md)-এর মতো, `TimeField`-এর নিজের কোনো উচ্চতা নেই: `height: 1` লিখুন। `value` হলো `time_format`-এর বানানে লাইনের লেখা; ফিল্ডটি তৈরি হওয়ার পরে এটি বসান।

12-ঘণ্টার একটি ফরম্যাট (`%I:%M %p`) `am`/`pm` দিয়ে পড়া ও লেখা হয়; `%S` ছাড়া একটি ফরম্যাট ঘড়ির মুখ থেকেও সেকেন্ড বাদ দেয়।

## Python-এ

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `label_text` | `""` | ক্যাপশন, একটি `~A~` অংশ সহ। |
| `label_width` | `12` | লাইন শুরু হওয়ার আগে ক্যাপশন কত কলাম নেয়। |
| `time_format` | `"%H:%M:%S"` | লাইনটি একটি সময় কীভাবে লেখে, `strftime`-এর নির্দেশকে। |
| `value` | `""` | লাইনের লেখা (এর `MaskedLine`-এর `value`-এর একটি অ্যালিয়াস)। |

এর চাইল্ডগুলোর id আছে: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ও `picker` ([TimeButton](time-button.md))।

## কী

| কী | কাজ |
|---|---|
| অঙ্ক | ফরম্যাট যে জায়গাগুলো দেয় তার ওপর টাইপ হয় |
| Up, Down | ক্যারেটের নিচের স্থান অনুযায়ী সময় এক ধাপ বদলায়, দিনের শেষ থেকে ঘুরে শুরুতে এসে |
| Alt+Down | ঘড়ির মুখ নামায় |
| Alt+অক্ষর | ক্যাপশনের চিহ্নিত অক্ষর লাইনটিতে ফোকাস দেয় |

ধাপ বদলানো ঘড়ির মতোই হাতে নিয়ে চলে: `23:59:30`-এর সঙ্গে এক মিনিট হলো `00:00:30`।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
