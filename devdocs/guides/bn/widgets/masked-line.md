<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

এমন একটি লাইন যার অঙ্কগুলোর জায়গা নির্দিষ্ট: একটি তারিখ, একটি সময়, একটি ফাইলের মোড। বিভাজকগুলো লাইনেরই অংশ এবং তার ওপর টাইপ করা যায় না; কেবল একটি অঙ্কই ঢোকে, অঙ্কের জন্য রাখা জায়গায়। ভেতরে এটি একটি [InputLine](input-line.md), তাই এটি সেখানেই বসে যেখানে একটি InputLine বসত।

![একটি ডায়ালগে দুটি মাস্কড লাইন: একটি তারিখ এবং একটি অক্টাল ফাইল মোড](../../en/widgets/shots/masked-line.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` হলো আকৃতি: `9` একটি অঙ্কের জায়গা, `A` 12 ঘণ্টার সময়ের `am`/`pm`-এর `a` বা `p`-এর জায়গা, আর বাকি সবকিছু যেমন আছে তেমনই আঁকা হয় এবং টপকে যাওয়া হয়। `mask_for("%d-%m-%Y")` (একই মডিউলে) একটি `strftime` ফরম্যাট থেকে মাস্ক তৈরি করে।

## Python-এ

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` হলো পুরো লেখা, বিভাজকসহ। ফাঁকা লাইন একটি অঙ্ক না ঢোকা পর্যন্ত ফাঁকাই থাকে; তারপর একটি ফাঁকা জায়গা হলো একটি স্পেস, তাই তারিখ হিসেবে পড়ার আগে `value` যাচাই করুন।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `mask` | `""` | আকৃতি: `9` একটি অঙ্কের জায়গা, `A` একটি `am`/`pm` জায়গা, বাকি সবকিছু আক্ষরিক। |
| `base` | `10` | একটি জায়গা কোন অঙ্কগুলো নেয়, `0` থেকে `base - 1`; ফাইল মোডের জন্য আট। |
| `page_keys` | `True` | PgUp ও PgDn জায়গাটিকে দশ করে বদলায় কি না; বন্ধ থাকলে এরা বাইরের দিকে চলে যায়। |
| `value` | `""` | লেখা, [InputLine](input-line.md)-এর মতো। |

## কী

| কী | কাজ |
|---|---|
| একটি অঙ্ক | ক্যারেটের নিচের জায়গা মুছে লেখে; ক্যারেট পরের জায়গায় চলে যায় |
| `a`, `p` | `am`/`pm` জায়গাটি বসায়, ক্যারেট যেখানেই থাকুক |
| Left, Right, Home, End | জায়গাগুলোর মধ্যে চলাচল |
| Up, Down | ক্যারেটের নিচের সংখ্যাটিকে জায়গাটির মান অনুযায়ী বাড়ায় বা কমায়, হাতে-রাখা ও ঘুরে আসা সহ |
| PgUp, PgDn | তার দশগুণ করে বাড়ায় বা কমায় |
| Delete, Backspace | ক্যারেটের নিচের জায়গা ফাঁকা করে; Backspace তারপর এক ঘর পিছিয়ে যায় |
| Alt+Down | একটি [DateField](date-field.md) বা একটি [TimeField](time-field.md)-এ এর বোতামের পিকার খোলে |

অন্য প্রতিটি কী প্রত্যাখ্যান করা হয়, অক্ষর ও পেস্টসহ, ডায়ালগের নিজের কীগুলো বাদে।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
