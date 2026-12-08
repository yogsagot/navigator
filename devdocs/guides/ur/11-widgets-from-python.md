<!-- source: 5d5c54aadec6 -->
# Python سے ویجٹس

مارک اپ جو کچھ کرتا ہے وہ سب Python میں کیا جا سکتا ہے: مارک اپ صرف Python جنریٹ کرتا ہے۔ یہ صفحہ کوڈ میں ویجٹس بناتا ہے، بدلتا ہے، بائنڈ کرتا ہے، ڈھونڈتا ہے، انہیں فوکس دیتا ہے اور ہٹاتا ہے، اور ان اصولوں کو سمیٹتا ہے جو مشکل میں ڈالتے ہیں۔

## بنانا

ہر [`Widget`](../../reference/navkit/widget.md#widget) اپنی جیومیٹری اور `parent` کو کی ورڈ آرگیومنٹس کے طور پر لیتا ہے۔ کمپوننٹ ہر وہ پراپرٹی بھی لیتا ہے جو وہ ڈکلیئر کرتا ہے:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

کمپوننٹ کا مارک اپ جو بھی بچہ بناتا ہے وہ کنسٹرکٹر کے بعد پہلے سے موجود ہوتا ہے: `dialog.ok`، `dialog.cancel`، `host.entry`۔

## جوڑنا اور جگہ دینا

`parent.add(child)` (یا کنسٹرکٹر میں `parent=`) ویجٹ کو جوڑتا ہے۔ اگر اسے ایسے ویجٹ میں جوڑا جائے جو پہلے سے اسکرین پر ہے تو اسے فوراً لے آؤٹ اور ماؤنٹ کیا جاتا ہے۔

سادہ `Widget` والدین اپنے بچوں کو اپنے سائز میں پھیلاتا ہے، جب تک کوئی سمت **بائنڈ** نہ ہو۔ کسی بچے کو خود جگہ دینے کے لیے اسے بائنڈ کریں:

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

مارک اپ کمپوننٹ (ایک `Dialog`، ایک `Window`) کے بچے وہی رکھتے ہیں جو انہیں دیا جائے: کمپوننٹ کبھی اپنے بچوں کا لے آؤٹ نہیں کرتا۔

## آپ کا اپنا ویجٹ، اسکرین کے بغیر (headless) چلایا گیا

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

- ہر `on_*` ہینڈلر `async def` ہے؛ ہم وقت (synchronous) ہینڈلر کلاس بنتے وقت ہی رد کر دیا جاتا ہے۔
- ہینڈلر True لوٹاتا ہے جب اس نے ایونٹ استعمال کر لیا ہو۔
- ری ایکٹو ایٹریبیوٹ کہیں بھی لکھا جائے، جس چیز نے بھی اسے پڑھا وہ دوبارہ ڈرا ہوتی ہے۔

## پراپرٹیز بدلنا

ری ایکٹو ایٹریبیوٹ میں ویلیو لکھیں اور جو کچھ اسے پڑھتا ہے وہ پیچھے آتا ہے۔ دو چیزیں رد ہو جاتی ہیں یا نظر انداز:

- **زندہ بائنڈنگ پر ویلیو لکھنا ایکسیپشن پھینکتا ہے۔** پہلے `unbind()` کریں۔
- **کلیکشن کو بدلا جانا چاہیے، اس میں تبدیلی نہیں کی جانی چاہیے**، تاکہ اسے تبدیل شدہ گنا جائے: `w.items = [*w.items, "new"]`، کبھی `w.items.append("new")` نہیں۔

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

`unbind()` ایٹریبیوٹ کو اس کی ڈکلیریشن سے پکارتا ہے (`Widget.width`، `Label.text`)، سٹرنگ سے نہیں۔

**yielding** بائنڈنگ ایک پہلے سے طے شدہ ویلیو ہے جسے سادہ اسائنمنٹ رد ہونے کے بجائے بدل دیتی ہے۔ مارک اپ کے ترجمہ شدہ کیپشن اسی طرح بائنڈ ہوتے ہیں، اسی لیے `text: "O~K~"` کے اوپر `dialog.ok.text = "~S~ave"` کام کرتا ہے:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

ویجٹ کی شکل `inline_style` یا `merge_style()` سے لکھی جاتی ہے؛ اس کا `style` کمپیوٹڈ ہے اور اس میں ویلیو نہیں لکھی جا سکتی۔

## ایفیکٹس `mounted()` میں ہوتے ہیں

[`effect`](../../reference/navkit/reactive.md#effect) ایک فنکشن ابھی چلاتا ہے اور پھر ہر بار جب اس کی پڑھی ہوئی چیز بدلے۔ ویجٹ کو ہٹانا اس کے ایفیکٹس ختم کر دیتا ہے، اس لیے جو ویجٹ ہٹایا اور واپس رکھا جا سکتا ہے (ہر ڈائیلاگ باکس، ہر ونڈو) وہ انہیں [`mounted()`](../../reference/navkit/widget.md#widgetmounted) میں ڈکلیئر کرتا ہے، جو ہر جوڑنے پر چلتا ہے۔ ری ایکٹو گراف سے باہر کی کوئی بھی چیز (ٹائمر، پروسیس) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) میں چھوڑیں۔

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

چلتے لوپ کے باہر، تبدیلی اور ایفیکٹ کے کیے ہوئے کام کو پڑھنے کے درمیان `navigator.testing` سے `settle()` کال کریں۔

## ویجٹس ڈھونڈنا

کوئی کوئری لینگویج نہیں؛ درخت سادہ ایٹریبیوٹس ہے۔

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| کس تک پہنچنا ہے | کیا استعمال کریں |
|---|---|
| مارک اپ کا بچہ | اس کی `id` بطور ایٹریبیوٹ: `dialog.ok`، `field.entry` |
| درخت | `widget.children`، `widget.parent` |
| ایپلیکیشن | `widget.application` (جوڑے جانے تک None) |
| جس کے پاس کی بورڈ ہے | `app.focused` |
| سب سے اوپر والا ڈائیلاگ باکس یا مینو | `app.modal` |
| ونڈوز | `desktop.windows()`، `desktop.active_window` |
| ڈائیلاگ باکس کے کنٹرول | `dialog.controls()` |

`Widget.name` وہ ہے جس سے اسٹائل شیٹ میں `#name` سلیکٹر میچ کرتا ہے؛ یہ id نہیں ہے۔

## فوکس

[`focus()`](../../reference/navkit/widget.md#widgetfocus) ویجٹ کو کی بورڈ دیتا ہے اور بتاتا ہے کہ کیا یہ ممکن ہوا: ویجٹ کے پاس `can_focus` ہونا چاہیے، وہ نظر آنے والا ہو، غیر فعال نہ ہو، جڑا ہوا ہو، اور اگر کوئی ڈائیلاگ باکس سب سے اوپر ہو تو اس کے اندر ہو۔ `app.focus_next()` اور `app.focus_next(reverse=True)` Tab اور Shift+Tab ہیں۔

**فوکس اسی کال میں منتقل کریں جو دکھائی جانے والی چیز بدلتی ہے**، کبھی ایفیکٹ سے نہیں، جو ایونٹس کے پورے بیچ (batch) کے بعد ہی چلتا ہے:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

ڈائیلاگ باکس یا ونڈو بتاتی ہے کہ کی بورڈ پہلے کس کنٹرول کو ملے، `first_focus` سے، مارک اپ میں یا کی ورڈ آرگیومنٹ کے طور پر۔

## ہٹانا

`parent.remove(child)` بچے اور اس کے نیچے ہر چیز کو ان ماؤنٹ کرتا ہے، ان کا `unmounting()` چلاتا ہے، ان کے ایفیکٹس ختم کرتا ہے اور اگر فوکس اندر تھا تو اسے ہٹا دیتا ہے۔ ویجٹ بعد میں دوبارہ جوڑا جا سکتا ہے۔

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## ونڈوز اور ڈائیلاگ باکس بند کرنا

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

کبھی ڈائیلاگ باکس یا ونڈو کو ہاتھ سے اس کے والدین سے نہ ہٹائیں: `close()` اس کا انتظار کرنے والے کو جواب بھی دیتا ہے اور اگلی ونڈو کو فعال کرتا ہے۔

## ہینڈلرز سے ڈائیلاگ باکس شروع کرنا

جو ہینڈلر ڈائیلاگ باکس کا انتظار (await) کرے وہ پروگرام کو منجمد کر دیتا ہے: اس نے وہ لوپ روک رکھا ہوتا ہے جو ڈائیلاگ باکس کو ڈرا کرتا اور اس کی کلیدیں پہنچاتا۔ کام کو `spawn` سے شروع کریں اور لوٹ جائیں:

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

`spawn` کو چلتی ہوئی ایپلیکیشن چاہیے؛ جو ویجٹ کسی ایپلیکیشن سے جڑا نہ ہو اس پر یہ ایکسیپشن پھینکتا ہے۔
