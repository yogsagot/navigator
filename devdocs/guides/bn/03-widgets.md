<!-- source: 80b88576cd08 -->
# উইজেট

একটি [`Widget`](../../reference/navkit/widget.md#widget) হলো একটি ট্রির ভেতরে একটি আয়তক্ষেত্র। এটি নিজের সেলগুলো নিজে আঁকে, কিবোর্ড নিতে পারে, এবং তার দিকে লক্ষ্য করা মাউস ইভেন্টগুলো পায়। স্ক্রিনের সবকিছু, একটি প্যানেল সারির ফ্রেম থেকে গোটা ডেস্কটপ পর্যন্ত, একেকটি উইজেট।

## জ্যামিতি

`x`, `y`, `width` ও `height` রিঅ্যাক্টিভ এবং **প্যারেন্টের সাপেক্ষে**। রুট থাকে স্ক্রিনের মূলবিন্দুতে।

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

প্রতিবার আকার বদলালে অ্যাপ্লিকেশন রুটের ওপর [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) কল করে। ডিফল্টভাবে একটি উইজেট পুরো জায়গাটা নেয় এবং তা তার চাইল্ডদের দেয়, তবে যে দিকে বাইন্ডিং আছে সেটি বাদ দিয়ে। তাই **Python থেকে বসানো উইজেট তার দিকগুলো বাইন্ড করে**, মান দেয় না; নইলে প্রথম লেআউটেই এটি তার প্যারেন্টের সমান বড় হয়ে যায়:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ও [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) হলো [বাইন্ডিং](04-reactive.md)-এর সংক্ষিপ্ত রূপ; অন্য যেকোনো আকারের জন্য নিজের একটি `bind()` লিখুন:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

মার্কআপে জ্যামিতি প্রপার্টি ও `anchors:` হিসেবে লেখা হয়, এবং তার সবই বাইন্ড করা।

## আঁকা

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) উইজেটটি আঁকে, কিন্তু তার চাইল্ডদের নয়। [`Surface`](../../reference/navkit/screen.md#surface) ঠিক উইজেটটুকুই ঢেকে রাখে, তাই `0, 0` থেকে আঁকুন; বাইরের কিছুতে পৌঁছানো যায় না।

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) একটি আয়তক্ষেত্র ভরাট করে।
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) একটি স্ট্রিং আঁকে এবং ব্যবহৃত সেলের সংখ্যা ফেরত দেয়।
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) একটি স্ট্রিং কয়েকটি স্টাইলে আঁকে, যা `(text, style)` জোড়া হিসেবে দেওয়া হয়।
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) একটি ফ্রেম আঁকে।

**লেখা `draw_text`/`draw_runs` দিয়ে আঁকুন, কখনো এক সেল করে নয়।** এগুলো হিব্রু ও আরবি, চওড়া অক্ষর ও সংযুক্ত চিহ্ন (combining marks) সাজায়, এবং ডান থেকে বাঁয়ে স্ক্রিনে উল্টে দেয়। হাইলাইট করা অক্ষরসহ একটি ক্যাপশন হলো একটিমাত্র `draw_runs` কল:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

রং আসে স্টাইলশিট থেকে: উইজেটের জন্য `self.style`, আর এটি যে নামযুক্ত অংশ আঁকে তার জন্য `self.part_style("row", selected=True)` (দেখুন [স্টাইলশিট](06-stylesheets.md))। [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) চাইল্ডদের ওপরে আঁকে, এমন সাজসজ্জার জন্য যা সবার ওপরে থাকতে হবে।

## ট্রি

[`add(child)`](../../reference/navkit/widget.md#widgetadd) চাইল্ডটিকে শেষে যোগ করে এবং ফেরত দেয়; শেষ চাইল্ড থাকে সবার ওপরে। [`remove(child)`](../../reference/navkit/widget.md#widgetremove) সেটিকে এবং তার নিচের সবকিছুকে আলাদা করে দেয়। `parent` ও `children` নাম যা বলে তা-ই।

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

একটি চাইল্ডকে কনস্ট্রাক্টরেও তার প্যারেন্ট দেওয়া যায়: `Label(parent=dialog)`।

## জীবনচক্র: `mounted()` ও `unmounting()`

একটি উইজেট *মাউন্ট করা* থাকে যতক্ষণ এটি কোনো অ্যাপ্লিকেশনের ট্রিতে আছে ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))। ট্রিতে যোগ হলেই [`mounted()`](../../reference/navkit/widget.md#widgetmounted) কল করা হয় (প্যারেন্ট আগে); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ঠিক বেরিয়ে যাওয়ার আগে (চাইল্ড আগে)। দুটিই সাধারণ সিঙ্ক্রোনাস মেথড।

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

ইফেক্টও `mounted()`-এ তৈরি হয়; `remove()` সেগুলো নিষ্পত্তি (dispose) করে (দেখুন [রিঅ্যাক্টিভ মান](04-reactive.md))।

## ফোকাস

কী যায় [`Application.focused`](../../reference/navkit/application.md#applicationfocused)-এ। যে উইজেট কী চায় সে `can_focus = True` সেট করে এবং [`focus()`](../../reference/navkit/widget.md#widgetfocus) দিয়ে কিবোর্ড নেয়। [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) ট্যাব ক্রম ধরে এগোয় (দৃশ্যমান, ফোকাস নিতে পারে এমন উইজেট, ট্রির ক্রমে)।

একটি কী প্রথমে ফোকাসে থাকা উইজেটে যায়, তারপর তার প্রতিটি পূর্বপুরুষে, যতক্ষণ না কোনো হ্যান্ডলার `True` ফেরত দেয়। কোনো কিছু ফোকাসে না থাকলে এটি শুধু রুটে পৌঁছায়।

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` সেট করুন `__init__`-এ বা মার্কআপে, কখনো সাধারণ ক্লাস অ্যাট্রিবিউট হিসেবে নয়: সেটি রিঅ্যাক্টিভটিকে ঢেকে দেবে।

## কী ও মাউস

`on_key` পায় একটি [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` হলো পুরো কী (`"ctrl+shift+f6"`), `matches()` স্পেকের সঙ্গে তুলনা করে, `char` হলো টাইপ করা লেখা, `is_printable` বলে সেটি ঢোকাতে হবে কি না।

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` একটি [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) পায় **উইজেটের নিজের স্থানাঙ্কে**। এটি প্রতিটি মাউস রিপোর্ট, নড়াচড়া ও চাকা সহ, তাই `action` ও `button` পরীক্ষা করুন। ডাবল ক্লিক আসে তার চাপার পরে একটি `DoubleClickEvent` (`on_double_click`) হিসেবে; পেস্ট আসে একটি `PasteEvent` (`on_paste`) হিসেবে, যা কী-র মতোই ফোকাস পথে দেওয়া হয়।

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

লম্বা `on_key`-এর চেয়ে কমান্ডে বাঁধা কী ভালো উপায়; দেখুন [ইভেন্ট, কমান্ড ও কী](05-events-commands-keys.md)।

## মোডাল উইজেট ও ওভারলে

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) একটি উইজেটকে রুটের শেষ চাইল্ড হিসেবে যোগ করে, সবকিছুর ওপরে। `modal = True` থাকা উইজেট মাউন্ট থাকাকালীন সব ইনপুট নেয়: ফোকাস এর ভেতরেই থাকে, বাইরের ক্লিক কিছুতেই পৌঁছায় না, আর অ্যাপ্লিকেশনের নিজের কী টেবিল সরে দাঁড়ায়। এটি সরালে ফোকাস ফিরে যায়।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

ডায়ালগ বক্স, উইন্ডো ও মেনু এর ওপরেই গড়া; navml-এর `Dialog.execute()` নিজেকে ওভারলে করে এবং বন্ধ হলে উত্তর দেয় ([ডায়ালগ বক্স ও কন্ট্রোল](09-dialogs-and-controls.md))। এখানকার পপআপের মতো একই কারণে ডায়ালগ বক্সের জ্যামিতি বাইন্ড করা থাকতে হবে।

## কার্সর

টার্মিনালের কার্সর শুধু সেখানেই দেখানো হয় যেখানে ফোকাস পথের কোনো উইজেট তা চায়। [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) উইজেটের নিজের স্থানাঙ্কে `(x, y)` ফেরত দেয়, অথবা `None`। এর আকৃতি হলো [`caret`](../../reference/navkit/widget.md#widgetcaret) স্টাইল প্রপার্টি।

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
