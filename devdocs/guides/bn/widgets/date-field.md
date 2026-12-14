<!-- source: 9a294b3f4fbf -->
# DateField

একটি ক্যাপশন, একটি তারিখ ধরে রাখা লাইন, এবং `▐↓▌` বোতাম, যা একটি তারিখ বেছে নেওয়ার জন্য ক্যালেন্ডার নামায়: একটি [Field](field.md), যার ইতিহাস বোতামটি একটি [DateButton](date-button.md)। লাইনটি একটি [MaskedLine](masked-line.md), যার অঙ্কগুলো `date_format` যে জায়গা দেয় সেখানে বসে।

![একটি ডায়ালগে 15-03-2026 ধরে রাখা একটি তারিখ ফিল্ড](../../en/widgets/shots/date-field.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

একটি [Field](field.md)-এর মতো নয়, `DateField`-এর নিজস্ব কোনো উচ্চতা নেই: `height: 1` লিখুন। `value` হলো লাইনের লেখা, `date_format`-এর বানানে। Python থেকে এর প্রাথমিক মান দিন (`dialog.due.value = "15-03-2026"`) এবং একইভাবে পড়ে নিন; `datetime.datetime.strptime(value, format)` এটিকে একটি তারিখে পরিণত করে।

## Python-এ

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `label_text` | `""` | ক্যাপশন, একটি `~A~` অংশসহ। |
| `label_width` | `12` | লাইন শুরুর আগে ক্যাপশন কতগুলো কলাম নেয়। |
| `date_format` | `"%d-%m-%Y"` | লাইনটি একটি তারিখ কীভাবে লেখে, `strftime`-এর নির্দেশকে। |
| `value` | `""` | লাইনের লেখা (তার `MaskedLine`-এর `value`-এর একটি অ্যালিয়াস)। |

এর চাইল্ডদের id আছে: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ও `picker` ([DateButton](date-button.md))।

## কী

| কী | কাজ |
|---|---|
| অঙ্ক | ফরম্যাট যে জায়গাগুলো দেয়, সেখানে ওপর দিয়ে টাইপ হয় |
| Up, Down | ক্যারেটের নিচের জায়গা অনুযায়ী তারিখ এক ধাপ বদলায়: এক বা দশ দিন, এক বা দশ মাস, এক থেকে হাজার বছর |
| Alt+Down | ক্যালেন্ডার নামায় |
| Alt+অক্ষর | ক্যাপশনের চিহ্নিত অক্ষর লাইনে ফোকাস দেয় |

ধাপে বদল একটি ক্যালেন্ডারের মতোই পরের এককে গড়ায়: `31-10-2026`-এর সাথে এক দিন হলো `01-11-2026`।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
