<!-- source: 712ab3f62a2c -->
# HistoryList

আগে টাইপ করা লাইনগুলোর তালিকা, যা একটি ইনপুট লাইনের পাশের `▐↓▌` বোতাম তার ওপর নামায়: Turbo Vision-এর `THistory` ও `THistoryWindow`। আপনি বোতামটি বসান, একটি `History`; তালিকাটি, একটি `HistoryList`, হলো যা বোতামটি খোলে। একই `history_id`-এর নাম দেওয়া প্রতিটি বোতাম একটি তালিকা ভাগাভাগি করে, যা সেশনের মাঝে ডেটাবেসে রাখা থাকে।

![একটি "Find" ডায়ালগ, যার ইতিহাস লাইনের ওপর নামানো, কার্সর দ্বিতীয় এন্ট্রিতে](../../en/widgets/shots/history-list.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

বোতামটি তার লাইনের ঠিক পরে যায় এবং `link` দিয়ে লাইনটির নাম দেয়। একটি [Field](field.md) হলো একটি ক্যাপশন, একটি লাইন ও এই বোতাম, এক সাথে: একটি ফিল্ডে `history_id: "find"` দিলেই যথেষ্ট।

## Python-এ

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` হলো সেই ভান্ডার যা প্রতিটি বোতাম ব্যবহার করে: `add(id, text)` একটি লাইন সবার ওপরে রাখে (একটি তালিকা কুড়িটি রাখে, নতুনটি আগে), `entries(id)` একটি তালিকা পড়ে ফেরত দেয়, `remove` ও `clear` ভুলে যায়। ছবির তালিকাটি `History.open()` নামিয়েছে, যেমন লাইনে Down করে। এটি আগে লাইনের নিজস্ব `on_key` লিখে রেখেছিল, তাই তালিকাটি দ্বিতীয় এন্ট্রিতে খোলে, তার আগেরটিতে।

যা টাইপ করা হয় তা মনে রাখতে আর কিছু করতে হয় না: ডায়ালগ গ্রহণ করলে ইতিহাসসহ প্রতিটি লাইন লেখা হয়, আর বাতিল করলে কিছুই লেখা হয় না। নিজে এটি করতে `button.record()` কল করুন।

### বদলে একটি স্থির তালিকা

`choices` দেওয়া একটি বোতাম ইতিহাসের বদলে সেগুলো নামায়: প্রোগ্রাম যে তালিকা দেয়, যেমন কোন কোন ব্যবহারকারীকে একটি ফাইল দেওয়া যেতে পারে। এটি কিছুই লিখে রাখে না, লাইনে যে এন্ট্রি আগে থেকেই আছে তাতে খোলে, এবং টাইপ করলে এতে খোঁজা হয়।

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## প্রপার্টি

`History`, বোতামটি:

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `link` | `None` | যে [InputLine](input-line.md)-এর লেখা এটি মনে রাখে ও বদলে দেয়। |
| `history_id` | `""` | কোন তালিকা; একই id-এর নাম দেওয়া প্রতিটি বোতাম এটি ভাগাভাগি করে। |
| `choices` | `[]` | খালি না থাকলে, ইতিহাসের বদলে নামানোর জন্য একটি স্থির তালিকা। |

`store` হলো যে `HistoryStore` এটি পড়ে, `HISTORY`, যদি না প্রোগ্রাম অন্য একটি দেয়। এটি যে `HistoryList` নামায় তা একটি [ListViewer](list-viewer.md), প্রতিটি পাশে লাইনের চেয়ে এক কলাম চওড়া ও আট সারি উঁচু, ডায়ালগের সীমায় কাটা।

## ইভেন্ট ও কী

| কী | কাজ |
|---|---|
| লাইনে Down, বা `▐↓▌`-এ একটি ক্লিক | লাইনটি লিখে রাখে ও তালিকা নামায় |
| Enter, একটি ডাবল-ক্লিক | এন্ট্রিটি লাইনে বসায়, পুরোটা নির্বাচিত, যাতে টাইপ করলে তা বদলে যায় |
| Esc | তালিকা বন্ধ করে; লাইন যেমন ছিল তেমনই থাকে |
| Del | কার্সরের নিচের এন্ট্রি ভুলে যায় (কেবল ইতিহাসে) |
| টাইপ করা | একটি `choices` তালিকায় খোঁজে: এভাবে শুরু হওয়া প্রথম এন্ট্রি |

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `History` ও `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [ডেটাবেস](../12-database.md)
