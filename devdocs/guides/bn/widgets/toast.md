<!-- source: 4c2eabd8dc21 -->
# Toast

একটি ক্ষণিকের বার্তা: ফ্রেমে ঘেরা একটি ছোট বক্স যা জানায় যে কিছু একটা ঘটেছে, যেমন পটভূমিতে একটি কপি শেষ হয়েছে, এবং কয়েক সেকেন্ড পরে বা ক্লিক করলে নিজে থেকেই চলে যায়। এটি কখনো কীবোর্ড নেয় না এবং কোনো উত্তরের অপেক্ষা করে না; তার জন্য একটি [Dialog](dialog.md) ব্যবহার করুন।

![পর্দার নিচে ডান কোণে Copy শিরোনামের একটি টোস্ট, যাতে লেখা 12 files copied](../../en/widgets/shots/toast.svg)

## মার্কআপে

টোস্ট তৈরি হয় যখন কিছু ঘটে, তাই এটি ঘোষণা না করে একটি হ্যান্ডলার থেকে দেখানো হয়। তবুও একটি উইন্ডো একে নিজের একটি জায়গা দিতে পারে:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` একটি ঘোষিত টোস্টকে স্থায়ীভাবে রাখে। যেটি নিজে থেকে চলে যায় সেটি ট্রি থেকে সরিয়ে ফেলা হয়, এবং পরের বার দেখানোর মতো মার্কআপের কাছে আর কিছুই থাকত না।

## Python-এ

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

যে উইজেটের ওপরে এটি দেখায় তাতে এটি যোগ করুন, সাধারণত রুটে: `app.root.add(toast)`। এর উচ্চতা ও প্রস্থ বাইন্ড করা হয়, সরাসরি বসানো হয় না, নইলে রুটের লেআউট একে পুরো পর্দার সমান বড় করে দেয়; আকার বদলানোর পরেও এটিকে কোণে রাখতে `x` ও `y`-ও বাইন্ড করুন। মাউন্ট হওয়ার মুহূর্ত থেকে এটি তার `seconds` গোনে, এবং সেগুলো পেরোলে বা এতে ক্লিক করলে নিজেকে সরিয়ে নেয়; এ খবর পেতে `gone`-কে একটি callable দিন, যেমন একগুচ্ছ টোস্টের ফাঁক বুজিয়ে দিতে:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` একটিকে তখনই সরিয়ে দেয়।

## প্রপার্টি

| প্রপার্টি | ডিফল্ট | বিবরণ |
|---|---|---|
| `text` | `""` | এটি যা বলে, এক লাইনে। |
| `title` | `""` | ওপরের কিনারায়, যেমন একটি উইন্ডোর শিরোনাম থাকে। |
| `seconds` | `5.0` (`TOAST_SECONDS`) | এটি কতক্ষণ থাকে; ক্লিক না করা পর্যন্ত রাখতে `0.0` বা তার কম। একটি float: `seconds=0` প্রত্যাখ্যান করা হয়। |
| `natural_width` | গণিত | এটি কতটা চওড়া হতে চায়: লেখা, দুই পাশে একটি স্পেস ও ফ্রেমসহ, অথবা শিরোনামের জায়গা। |
| `gone` | `None` | টোস্টটি চলে যাওয়ার পর টোস্টসহ ডাকা হয়। |

এর উচ্চতা 3 সারি। এতে বাঁ-ক্লিক করলে এটি সরে যায়। এর রঙ স্টাইলশিটের `Toast` নিয়ম থেকে আসে, Navigator-এর থিমগুলোতে টুলটিপের রঙ।

## আরও দেখুন

- [লাইব্রেরি রেফারেন্সে `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), নিজে থেকে আসা-যাওয়া করা অন্য বক্সটি
- উত্তরের অপেক্ষা করা বার্তার জন্য [Dialog](dialog.md)
