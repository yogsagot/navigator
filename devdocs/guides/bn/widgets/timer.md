<!-- source: 2693d2f09389 -->
# Timer

একটি অদৃশ্য উইজেট, যা প্রতি `interval` মিলিসেকেন্ডে একটি `TimerEvent` তোলে, যাতে এটি যার ভেতরে বসে সেটি তা `on_timer` হিসেবে সামলায়। এটি কিছুই আঁকে না এবং কোনো জায়গা নেয় না: একে একটি ট্রিতে রাখুন, মাউন্ট করা থাকাকালীন এটি টিক দিতে থাকে।

![একটি ডায়ালগ, যা বলছে এটি 10 সেকেন্ডে বন্ধ হবে, আর এর লেখা একটি টাইমার হালনাগাদ রাখে](../../en/widgets/shots/timer.svg)

## মার্কআপে

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

টাইমার একটি প্রপার্টি বদলায়, আর তার সঙ্গে বাইন্ড করা লেখা সেটিকে অনুসরণ করে। মার্কআপে একটি `on_timer:` লাইন হলো প্রতি টিকে চলা একটি স্টেটমেন্ট; তার বদলে একটি মেথডের নাম দিতে, টাইমারকে একটি `id` দিন এবং হাতে লেখা অংশে `on_<id>_timer` লিখুন।

## Python-এ

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

একটি `TimerEvent` অন্য যেকোনো পাঠানো (emit করা) ইভেন্টের মতো টাইমার থেকে বাইরের দিকে যায়, তাই `on_timer`-যুক্ত নিকটতম উইজেটটি এটি পায়; সামলানো হয়েছে বোঝাতে `True` ফেরত দিন। একটি টিক ইভেন্ট কিউ দিয়ে পৌঁছায়, তাই হ্যান্ডলারটি একটি কী-এর মতোই একটি ব্যাচে চলে, এবং এটি যা বদলায় তা পরের ফ্রেমে আঁকা হয়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `interval` | `1000` | ইভেন্টগুলোর মাঝে মিলিসেকেন্ড। `0` বা তার কম হলে এটি থামে; বদলালে গোনা আবার শুরু হয়। |

| ইভেন্ট | হ্যান্ডলার | যা বহন করে |
|---|---|---|
| `TimerEvent` | `on_timer` | কিছুই না। |

এটি কেবল মাউন্ট করা থাকাকালীন গোনে: একটি জীবন্ত ট্রিতে যোগ দেওয়ার সময় থেকে, বা আগেই মাউন্ট করা ট্রির ক্ষেত্রে অ্যাপ্লিকেশন শুরু হওয়ার সময় থেকে, সরানো না হওয়া পর্যন্ত। আবার বসালে নতুন করে গোনা শুরু হয়। এর ঘড়ি হলো অ্যাপ্লিকেশনের `call_every`; কোনো উইজেট লাগে না এমন পুনরাবৃত্তির জন্য সেটি সরাসরি ব্যবহার করুন।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), যা একই ঘড়িতে ঘোরে
- পাঠানো একটি ইভেন্ট কীভাবে চলে, তার জন্য [ইভেন্ট, কমান্ড ও কী](../05-events-commands-keys.md)
