<!-- source: 6222934c4d1d -->
# রিঅ্যাক্টিভ মান

একটি রিঅ্যাক্টিভ অ্যাট্রিবিউট দেখতে সাধারণ অ্যাট্রিবিউটের মতো, কিন্তু কে এটি পড়েছে তা মনে রাখে। এটি বদলালে এর থেকে বের করা সবকিছু পুরোনো হয়ে যায়; যে উইজেটগুলো এটি এঁকেছিল সেগুলো আবার আঁকে। এর সবই আছে [`navkit.reactive`](../../reference/navkit/reactive.md)-এ।

| ঘোষণা | এটি কী |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | একটি উৎস: আপনি যে মান দেন |
| [`computed`](../../reference/navkit/reactive.md#computed) | অন্যগুলো থেকে বের করা একটি মান, সেগুলো বদলানোর পর পড়া হলে আবার গণনা করা হয় |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *একটি ইনস্ট্যান্সের* রিঅ্যাক্টিভ অ্যাট্রিবিউট, যা একটি এক্সপ্রেশন অনুসরণ করে |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | একটি পার্শ্বপ্রতিক্রিয়া (side effect), যা তার ইনপুট বদলানোর পর আবার চলে |

## `reactive` ও `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__` আছে এমন যেকোনো অবজেক্ট এগুলো বহন করতে পারে; একটি [`Widget`](../../reference/navkit/widget.md#widget)-এ যেকোনো রিঅ্যাক্টিভ অ্যাট্রিবিউট বদলালে আবার আঁকার অনুরোধ যায়। পরিবর্তনযোগ্য (mutable) ডিফল্ট দিন `factory=` দিয়ে: `entries: list = reactive(factory=list)`।

**প্রতিটি লেখা অ্যানোটেশনের সঙ্গে মিলিয়ে দেখা হয়।** `count: int = reactive(0)` একটি `str` প্রত্যাখ্যান করে [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) দিয়ে (একটি `TypeError`)। যাচাই বাদ দিতে `Any` হিসেবে অ্যানোটেট করুন, অথবা একেবারেই করবেন না।

## কালেকশন বদলে দিতে হয়

পরিবর্তন ধরা পড়ে যখন অ্যাট্রিবিউটে একটি *ভিন্ন* মান দেওয়া হয়। একটি লিস্টকে জায়গায় বদলে আবার সেটিই দিলে কিছুই বদলায় না।

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## গণিত মান লিখতে পারে না

গণিত মান (computed) বিশুদ্ধ: এটি যেকোনো মুহূর্তে আবার চালানো হতে পারে, এমনকি আঁকার মাঝখানেও। এর ভেতর থেকে একটি রিঅ্যাক্টিভ অ্যাট্রিবিউটে মান দিলে [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) ওঠে। এর জন্য একটি ইফেক্ট ব্যবহার করুন।

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## বাইন্ডিং

`obj.attr = bind(lambda obj: ...)` একটি ইনস্ট্যান্সের অ্যাট্রিবিউটকে একটি এক্সপ্রেশন অনুসরণ করায়। এক্সপ্রেশনটি পায় সেই অবজেক্ট যার অ্যাট্রিবিউটটি; এটি অলসভাবে (lazily) চলে এবং শুধু তখনই আবার চলে যখন এটি যা পড়েছে তার কিছু বদলেছে। মার্কআপের প্রপার্টি এক্সপ্রেশনগুলো এতেই কম্পাইল হয়।

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **লাইভ বাইন্ডিংয়ের ওপর মান দিলে exception ওঠে।** আগে `unbind()` করুন, অথবা সেটি বদলাতে আরেকটি `bind()` দিন।
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) ও [`peek()`](../../reference/navkit/reactive.md#peek) অ্যাট্রিবিউটের নাম দেয় তার ক্লাস অ্যাট্রিবিউট দিয়ে (`Widget.width`), স্ট্রিং দিয়ে নয়।
- রিঅ্যাক্টিভ নয় এমন অ্যাট্রিবিউটে `bind()` শুধু সংরক্ষিত হয়: কিছুই অনুসরণ করে না। এর repr, `<unassigned binding ...>`, সেটা ধরিয়ে দেয়।
- যে উইজেট প্রপার্টি উইজেট নিজেই নেভিগেট করে, যেমন একটি প্যানেলের `path`, তা বাইন্ড করা যায় না: ব্যবহারকারী সরলে তাতে মান দেওয়া হয়। এর বদলে একটি শুরুর মান দিন।

## ইফেক্ট

একটি ইফেক্ট শুরুতেই একবার চলে (এভাবেই এটি জানে যে কী পড়ে), তারপর সেই মানগুলোর কোনোটি বদলালে আবার চলে। এটি চলে **ইভেন্টের ব্যাচের পরে, আঁকার আগে**, কখনো কোনো হ্যান্ডলারের মাঝখানে নয়। এটি মান দিতে পারে, থ্রেডের মাধ্যমে ডিস্ক পড়তে পারে, বা অন্য যেকোনো কিছু করতে পারে।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

যে উইজেট সরিয়ে আবার বসানো যায় তার জন্য **ইফেক্টের জায়গা `mounted()`**: [`remove()`](../../reference/navkit/widget.md#widgetremove) পুরো সাবট্রির ইফেক্ট নিষ্পত্তি (dispose) করে, আর আবার বসানো উইজেট আবার মাউন্ট হয়। `effect()` একটি হ্যান্ডেল ফেরত দেয়, যার `dispose()` এটিকে আগেই থামায়।

কোনো ইফেক্টের ভেতরে একটি মানের ওপর নির্ভর না করে সেটি পড়তে [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) ব্যবহার করুন, সাধারণত সেই অ্যাট্রিবিউট যাতে ইফেক্টটি মান দিতে যাচ্ছে।

## অ্যাপ্লিকেশন ছাড়া টেস্টিং

কোনো লুপ না চললে সারিতে থাকা ইফেক্টগুলো কেউ চালায় না। যে টেস্ট সরাসরি একটি মডেল বদলায়, সে assert করার আগে [`settle()`](../../reference/navigator/testing.md#settle) কল করে।

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
