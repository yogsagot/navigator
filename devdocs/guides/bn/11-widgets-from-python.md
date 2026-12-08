<!-- source: 5d5c54aadec6 -->
# Python থেকে উইজেট

মার্কআপ যা করে তার সবই Python-এ করা যায়: মার্কআপ কেবল Python জেনারেট করে। এই পাতায় কোডে উইজেট তৈরি, পরিবর্তন, বাইন্ড, খোঁজা, ফোকাস দেওয়া ও সরানো হয়, এবং যে নিয়মগুলো সমস্যা ঘটায় সেগুলো দিয়ে শেষ হয়।

## তৈরি করা

প্রতিটি [`Widget`](../../reference/navkit/widget.md#widget) তার জ্যামিতি ও `parent` কীওয়ার্ড হিসেবে নেয়। একটি কম্পোনেন্ট তার ঘোষিত প্রতিটি প্রপার্টিও নেয়:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

একটি কম্পোনেন্টের মার্কআপ যে চাইল্ডগুলো তৈরি করে, কনস্ট্রাক্টরের পরেই সেগুলো সব থাকে: `dialog.ok`, `dialog.cancel`, `host.entry`।

## যোগ করা ও বসানো

`parent.add(child)` (বা কনস্ট্রাক্টরে `parent=`) একটি উইজেট যুক্ত করে। ইতিমধ্যে স্ক্রিনে থাকা একটি উইজেটে যোগ করলে এটি সঙ্গে সঙ্গে লেআউট ও মাউন্ট হয়।

একটি সাধারণ `Widget` প্যারেন্ট তার চাইল্ডগুলোকে নিজের আকারে লেআউট করে, যদি না কোনো দিক **বাইন্ড করা** থাকে। একটি চাইল্ড নিজে বসাতে, সেটি বাইন্ড করুন:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

একটি মার্কআপ কম্পোনেন্টের (একটি `Dialog`, একটি `Window`) চাইল্ডগুলো তাদের যা দেওয়া হয় তা-ই রাখে: একটি কম্পোনেন্ট কখনো তার চাইল্ডগুলোকে লেআউট করে না।

## নিজের একটি উইজেট, হেডলেস চালানো

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- প্রতিটি `on_*` হ্যান্ডলার `async def`; ক্লাস তৈরির সময় একটি সিঙ্ক্রোনাস হ্যান্ডলার প্রত্যাখ্যাত হয়।
- ইভেন্টটি গ্রহণ করে নিলে একটি হ্যান্ডলার True ফেরত দেয়।
- যেকোনো জায়গায় লেখা একটি রিঅ্যাক্টিভ অ্যাট্রিবিউট, যা কিছু সেটি পড়েছে তার সবকিছু আবার আঁকে।

## প্রপার্টি পরিবর্তন

একটি রিঅ্যাক্টিভ অ্যাট্রিবিউটে মান বসান, আর যা কিছু সেটি পড়ে তা অনুসরণ করে। দুটি জিনিস প্রত্যাখ্যাত হয় বা হারিয়ে যায়:

- **একটি সক্রিয় বাইন্ডিংয়ের উপর মান বসালে এক্সেপশন ওঠে।** আগে `unbind()` করুন।
- **একটি কালেকশন পরিবর্তিত হিসেবে গণ্য হতে হলে সেটি বদলে দিতে হবে, ভেতরে পরিবর্তন করা নয়**: `w.items = [*w.items, "new"]`, কখনো `w.items.append("new")` নয়।

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` অ্যাট্রিবিউটের নাম তার ঘোষণা দিয়ে দেয় (`Widget.width`, `Label.text`), স্ট্রিং দিয়ে নয়।

একটি **yielding** বাইন্ডিং হলো একটি ডিফল্ট, যা একটি সাধারণ মান বসানো প্রত্যাখ্যান না করে বদলে দেয়। মার্কআপের অনুবাদ করা ক্যাপশনগুলো এভাবেই বাইন্ড করা, তাই `text: "O~K~"`-এর উপর `dialog.ok.text = "~S~ave"` কাজ করে:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

একটি উইজেটের চেহারা `inline_style` বা `merge_style()` দিয়ে লেখা হয়; তার `style` গণিত মান (computed) এবং তাতে মান বসানো যায় না।

## ইফেক্টের জায়গা `mounted()`

একটি [`effect`](../../reference/navkit/reactive.md#effect) একটি ফাংশন এখন চালায় এবং যা পড়েছে তা বদলালেই আবার চালায়। একটি উইজেট সরালে তার ইফেক্টগুলো বাতিল হয়, তাই যে উইজেট সরিয়ে আবার রাখা যায় (প্রতিটি ডায়ালগ, প্রতিটি উইন্ডো) সেটি এগুলো ঘোষণা করে [`mounted()`](../../reference/navkit/widget.md#widgetmounted)-এ, যা প্রতিবার যুক্ত হওয়ার সময় চলে। রিঅ্যাক্টিভ গ্রাফের বাইরের যেকোনো কিছু (একটি টাইমার, একটি প্রসেস) ছেড়ে দিন [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting)-এ।

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

চলমান লুপের বাইরে, একটি পরিবর্তন ও একটি ইফেক্ট কী করেছে তা পড়ার মাঝখানে `navigator.testing` থেকে `settle()` কল করুন।

## উইজেট খোঁজা

কোনো কোয়েরি ভাষা নেই; ট্রিটি সাধারণ অ্যাট্রিবিউট।

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| যেখানে পৌঁছাতে | ব্যবহার করুন |
|---|---|
| একটি মার্কআপ চাইল্ড | অ্যাট্রিবিউট হিসেবে তার `id`: `dialog.ok`, `field.entry` |
| ট্রি | `widget.children`, `widget.parent` |
| অ্যাপ্লিকেশন | `widget.application` (যুক্ত হওয়ার আগে None) |
| কীবোর্ড যার কাছে | `app.focused` |
| সবার উপরের ডায়ালগ বা মেনু | `app.modal` |
| উইন্ডোগুলো | `desktop.windows()`, `desktop.active_window` |
| একটি ডায়ালগের কন্ট্রোলগুলো | `dialog.controls()` |

`Widget.name` হলো যা একটি স্টাইলশিটের `#name` সিলেক্টর মেলায়; এটি id নয়।

## ফোকাস

[`focus()`](../../reference/navkit/widget.md#widgetfocus) একটি উইজেটকে কীবোর্ড দেয় এবং উত্তর দেয় পেরেছে কি না: এর `can_focus` থাকতে হবে, দৃশ্যমান হতে হবে, নিষ্ক্রিয় নয়, যুক্ত, এবং উপরে কোনো ডায়ালগ থাকলে তার ভেতরে। `app.focus_next()` ও `app.focus_next(reverse=True)` হলো Tab ও Shift+Tab।

**যে কলে দেখানো জিনিস বদলায় সেই একই কলে ফোকাস সরান**, কখনো একটি ইফেক্ট থেকে নয়, যা কেবল পুরো ইভেন্টের ব্যাচের পরে চলে:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

একটি ডায়ালগ বা উইন্ডো `first_focus` দিয়ে জানায় কোন কন্ট্রোল প্রথমে কীবোর্ড পাবে, মার্কআপে বা কীওয়ার্ড হিসেবে।

## সরানো

`parent.remove(child)` চাইল্ড ও তার নিচের সবকিছু আনমাউন্ট করে, তাদের `unmounting()` চালায়, তাদের ইফেক্টগুলো বাতিল করে, এবং ফোকাস ভেতরে থাকলে তা সরিয়ে নেয়। উইজেটটি পরে আবার যোগ করা যায়।

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## উইন্ডো ও ডায়ালগ বন্ধ করা

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

কখনো একটি ডায়ালগ বা উইন্ডো হাতে তার প্যারেন্ট থেকে সরাবেন না: `close()` যে এর জন্য await করছে তাকে উত্তরও দেয় এবং পরের উইন্ডোটি সক্রিয় করে।

## হ্যান্ডলার থেকে ডায়ালগ শুরু করা

যে হ্যান্ডলার একটি ডায়ালগের জন্য await করে, সেটি প্রোগ্রামকে জমিয়ে দেয়: যে লুপ ডায়ালগটি আঁকবে ও তার কী পৌঁছে দেবে, সেটিকেই সে আটকে রাখে। কাজটি `spawn` দিয়ে শুরু করুন এবং ফিরে যান:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn`-এর জন্য একটি চলমান অ্যাপ্লিকেশন লাগে; কোনো অ্যাপ্লিকেশনে যুক্ত নয় এমন উইজেটে এটি এক্সেপশন তোলে।
