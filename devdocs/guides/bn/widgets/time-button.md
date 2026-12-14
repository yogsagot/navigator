<!-- source: 5f9aca1879be -->
# TimeButton

একটি সময়ের লাইনের পাশের `▐↓▌`, এবং এটি যে `TimePicker` নামায়: একটি ছোট ঘড়ির মুখ, যাতে ঘণ্টা, মিনিট ও সেকেন্ড পাশাপাশি, আর প্রতিটির ওপরে ও নিচে একটি করে তীর। বোতামটি তার লাইন `time_format` অনুযায়ী পড়ে, সেই সময়ে (বা এখনকার সময়ে) খোলে, এবং বাছাই করা সময়টি একই বানানে লাইনে লিখে দেয়। একটি [TimeField](time-field.md) হলো একটি ক্যাপশন, একটি লাইন ও এই বোতাম, একসঙ্গে।

![একটি সময়ের লাইন, যার পিকার 09:30:00-এ নামানো](../../en/widgets/shots/time-button.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` সেই লাইনের নাম দেয় যা বোতামটি পড়ে ও ভরে। লাইনে Alt+Down পিকারটি নামায়, যেমন বোতামে একটি ক্লিক করে।

## Python-এ

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` কোড থেকে পিকারটি নামায়; এটি `TimePicker` ফেরত দেয়, বা লাইনটি সময় নিতে না পারলে `None`।

## TimePicker

| `TimePicker` প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `values` | `(0, 0, 0)` | ঘণ্টা, মিনিট ও সেকেন্ড, সবসময় 24-ঘণ্টার হিসেবে। |
| `column` | `0` | কীগুলো এদের কোনটি বদলায়: 0, 1 বা 2। |
| `seconds` | `True` | সেকেন্ড দেখানো ও বদলানো হয় কি না। |
| `twelve` | `False` | ঘণ্টা 1 থেকে 12 হিসেবে দেখানো হয় কি না, শেষে একটি `am`/`pm` কলামসহ। |

বোতামটি তার ফরম্যাট থেকে `seconds` ও `twelve` সেট করে: `%S` সেকেন্ড দেখায়, `%p` `am`/`pm` কলাম।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `link` | `None` | যে লাইন বোতামটি পড়ে ও ভরে। |
| `time_format` | `"%H:%M:%S"` | লাইন একটি সময় কীভাবে লেখে, `strftime`-এর নির্দেশকে। |

## কী

লাইনে:

| কী | কাজ |
|---|---|
| Alt+Down | পিকার নামায় |
| Up, Down | ক্যারেটের নিচের ঘর অনুযায়ী সময় এক ধাপ বদলায় |

পিকারে:

| কী | কাজ |
|---|---|
| Left, Right, Tab, Shift+Tab | ঘণ্টা, মিনিট বা সেকেন্ড বাছে |
| Up, Down | বাছাই করা অংশটি এক করে বদলায়, শেষে পৌঁছে আবার শুরুতে ফেরে |
| PgUp, PgDn | এটি দশ করে বদলায় |
| দুটি অঙ্ক | এটি সেট করে, এবং পরেরটিতে যায় |
| N | এখন |
| A, P | সকাল বা বিকেল, 12-ঘণ্টার মুখে |
| Enter | বাছে: সময়টি লাইনে যায় |
| Esc | বন্ধ করে, লাইন যেমন ছিল তেমন রেখে |

একটি সংখ্যায় ক্লিক সেটি বাছে, `▲` বা `▼`-এ ক্লিক সেটি এক ধাপ বদলায়, আর কোনো সংখ্যার ওপর চাকা ঘোরালে সেটিই বদলায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [ডায়ালগ ও কন্ট্রোল](../09-dialogs-and-controls.md)
