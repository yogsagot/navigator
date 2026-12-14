<!-- source: 78e589ee2582 -->
# ProgressBar

কাজ এগোনোর সঙ্গে সঙ্গে ভরে ওঠা একটি বার: `total`-এর মধ্যে `value`, DOS Navigator-এর গেজের অক্ষর দিয়ে আঁকা, সম্পন্ন অংশের জন্য `█` এবং বাকিটার জন্য `▒`। এটি ততটাই লম্বা, যতটা এটিকে যে বসায় সে বলে; পাশে শতাংশ বা গণনা লেখা আপনার কাজ।

![ফাইল কপি করা একটি ডায়ালগ, এর বার পাঁচ ভাগের দুই ভাগ ভরা এবং নিচে 40%](../../en/widgets/shots/progress-bar.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

কাজ যা গোনে তার সঙ্গে `value` ও `total` বাইন্ড করুন; দুটির যেকোনোটি বদলালেই বারটি আবার আঁকা হয়।

## Python-এ

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

থ্রেডে করা কাজ সাধারণ ফিল্ডে অগ্রগতি জানায়; সেগুলো লুপে `value`-তে কপি করুন (একটি টাইমার, বা পাঠানো একটি ইভেন্ট দিয়ে), কখনো থ্রেড থেকে সরাসরি নয়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `value` | `0` | কাজ কতদূর এগিয়েছে। |
| `total` | `0` | কাজ কতদূর যায়। `0` বা তার কম মানে কাজে কিছুই নেই, সম্পন্ন হিসেবে দেখানো হয়। |
| `fraction` | গণিত | কতটা সম্পন্ন, 0 থেকে 1। |
| `percent` | গণিত | পূর্ণ শতাংশ, নিচের দিকে রাউন্ড করা: শেষ হলেই কেবল 100। |

| স্টাইল প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `chars` | `dos` | অক্ষরগুলো: `dos` (`█▒`) বা `ascii` (`#.`)। |
| `::done` অংশ | উইজেটের স্টাইল | সম্পন্ন অংশ, যাতে একটি শিট বাকিটা থেকে আলাদা রঙ দিতে পারে। |

এর উচ্চতা ডিফল্টভাবে এক সারি। এর নিজের কোনো `tooltip` না থাকলে, মাউস এর ওপর রাখলে ঠিক কতটা সম্পন্ন, মোট কতটুকুর মধ্যে, এবং কতটা বাকি, তা দেখা যায়।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- যে কাজের শেষ বলা যায় না তার জন্য [Spinner](spinner.md)
- থ্রেড থেকে অগ্রগতি জানানোর জন্য [ইভেন্ট লুপ](../02-event-loop.md)
