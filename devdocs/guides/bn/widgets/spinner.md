<!-- source: b45439e2b546 -->
# Spinner

কাজ চলার সময় ঘুরতে থাকা একটি ঘর: এমন কাজের জন্য যার শেষ কখন তা বলা যায় না, যাতে *ফাইল পড়া হচ্ছে* বলা একটি বক্স আটকে যাওয়া প্রোগ্রামের মতো না দেখায়। স্ক্রিনে থাকা অবস্থায় এটি নিজে থেকেই প্রতি `interval` মিলিসেকেন্ডে এগিয়ে যায়।

![একটি ফাইল পড়তে থাকা বক্স, বার্তার পাশে একটি স্পিনার ঘুরছে](../../en/widgets/shots/spinner.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Python-এ

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

মাউন্ট হলে এটি ঘুরতে শুরু করে এবং সরিয়ে নিলে থামে: হাতে শুরু বা থামানোর কিছু নেই। স্থির রাখতে `interval`-কে `0` করুন, অথবা কাজ শেষ হলে একে লুকিয়ে ফেলুন (`visible`)।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `interval` | `100` | ফ্রেমগুলোর মধ্যে মিলিসেকেন্ড; `0` বা তার কম হলে স্থির থাকে। |
| `frame` | `0` | কোন ফ্রেম দেখা যাচ্ছে; এটি চিরকাল বাড়তে থাকে, ঘরটি সেটের দৈর্ঘ্যের মডুলো অনুযায়ী তা দেখায়। |

| স্টাইল প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `frames` | `auto` | যে অক্ষরগুলোর মধ্য দিয়ে এটি ঘোরে: `auto` ও `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) অথবা `ascii`। |

এর নিজের মানগুলো তৈরির পরে বসানো হয় (`spinner.interval = 0`), কীওয়ার্ড হিসেবে দেওয়া হয় না।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md), যে কাজের দৈর্ঘ্য জানা তার জন্য
- [Timer](timer.md), যা একই ঘড়িতে চলে
