<!-- source: 5d5c54aadec6 -->
# ویجت‌ها از Python

هر کاری که نشانه‌گذاری می‌کند در Python هم شدنی است: نشانه‌گذاری فقط Python تولید می‌کند. این صفحه ویجت‌ها را در کد
می‌سازد، تغییر می‌دهد، پیوند می‌دهد، پیدا می‌کند، فوکوس می‌دهد و برمی‌دارد، و قاعده‌هایی را که دردسر می‌سازند جمع‌بندی
می‌کند.

## ساختن

هر [`Widget`](../../reference/navkit/widget.md#widget) هندسه و `parent` خود را به‌صورت آرگومان کلیدی می‌گیرد. یک
مؤلفه هر ویژگی (property) را هم که اعلام می‌کند می‌گیرد:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

هر فرزندی که نشانه‌گذاری یک مؤلفه می‌سازد پس از سازنده از پیش وجود دارد: `dialog.ok`، `dialog.cancel`،
`host.entry`.

## افزودن و جای‌گذاری

`parent.add(child)` (یا `parent=` در سازنده) ویجتی را می‌پیوندد. اگر به ویجتی افزوده شود که از پیش روی صفحه است،
بی‌درنگ چیده و نصب (mount) می‌شود.

والدی که یک `Widget` ساده است فرزندانش را در اندازهٔ خودش می‌چیند، مگر آنکه ضلعی **پیوند داده شده** باشد. برای اینکه
فرزندی را خودتان جای دهید، آن را پیوند دهید:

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

فرزندان یک مؤلفهٔ نشانه‌گذاری (یک `Dialog`، یک `Window`) آنچه را به آن‌ها داده شده نگه می‌دارند: مؤلفه هرگز
فرزندانش را نمی‌چیند.

## ویجتی از خودتان، اجراشده بدون صفحه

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

- هر گردانندهٔ `on_*` یک `async def` است؛ گردانندهٔ همگام هنگام ساخته شدن کلاس رد می‌شود.
- گرداننده وقتی رویداد را مصرف کرده باشد True برمی‌گرداند.
- صفت واکنشی، هر جا که نوشته شود، هر چیزی را که آن را خوانده است بازرسم می‌کند.

## تغییر ویژگی‌ها

به یک صفت واکنشی مقدار بدهید و هر چه آن را می‌خواند دنبالش می‌آید. دو چیز رد می‌شود یا از دست می‌رود:

- **مقداردهی روی پیوند زنده استثنا پرتاب می‌کند.** نخست با `unbind()` پیوندش را بردارید.
- **مجموعه باید جایگزین شود، نه دست‌کاری**، تا تغییر یافته به شمار آید: `w.items = [*w.items, "new"]`، هرگز
  `w.items.append("new")`.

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

`unbind()` صفت را با اعلانش نام می‌برد (`Widget.width`، `Label.text`)، نه با یک رشته.

پیوند **واگذارنده** (yielding) مقدار پیش‌فرضی است که مقداردهی ساده به جای رد شدن جایگزینش می‌کند. عنوان‌های
ترجمه‌شدهٔ نشانه‌گذاری این‌گونه پیوند داده می‌شوند، و به همین دلیل `dialog.ok.text = "~S~ave"` روی `text: "O~K~"` کار
می‌کند:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

ظاهر ویجت با `inline_style` یا `merge_style()` نوشته می‌شود؛ `style` آن محاسبه‌شده است و نمی‌توان به آن مقدار داد.

## جای اثرها در `mounted()` است

یک [`effect`](../../reference/navkit/reactive.md#effect) تابعی را همین حالا و هر بار که آنچه خوانده تغییر کند اجرا
می‌کند. برداشتن ویجت اثرهایش را از بین می‌برد، پس ویجتی که می‌تواند برداشته و دوباره گذاشته شود (هر کادر گفتگو، هر
پنجره) آن‌ها را در [`mounted()`](../../reference/navkit/widget.md#widgetmounted) اعلام می‌کند که با هر بار پیوستن اجرا
می‌شود. هر چه را بیرون از گراف واکنشی است (یک زمان‌سنج، یک فرایند) در
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) رها کنید.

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

بیرون از حلقهٔ در حال اجرا، میان یک تغییر و خواندن کار یک اثر، `settle()` را از `navigator.testing` فرا بخوانید.

## پیدا کردن ویجت‌ها

زبان پرس‌وجویی در کار نیست؛ درخت از صفت‌های ساده تشکیل شده است.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| برای رسیدن به | به کار ببرید |
|---|---|
| فرزند نشانه‌گذاری | `id` آن به‌عنوان صفت: `dialog.ok`، `field.entry` |
| درخت | `widget.children`، `widget.parent` |
| برنامه | `widget.application` (تا پیوستن، None) |
| آنچه صفحه‌کلید را دارد | `app.focused` |
| کادر گفتگو یا منوی رویی | `app.modal` |
| پنجره‌ها | `desktop.windows()`، `desktop.active_window` |
| کنترل‌های کادر گفتگو | `dialog.controls()` |

`Widget.name` همان چیزی است که گزینشگر `#name` در برگهٔ سبک با آن جور می‌شود؛ شناسه نیست.

## فوکوس

[`focus()`](../../reference/navkit/widget.md#widgetfocus) صفحه‌کلید را به ویجت می‌دهد و پاسخ می‌دهد که آیا توانست:
ویجت باید `can_focus` داشته باشد، نمایان باشد، غیرفعال نباشد، پیوسته باشد، و اگر کادر گفتگویی رو باشد درون آن باشد.
`app.focus_next()` و `app.focus_next(reverse=True)` همان `Tab` و `Shift+Tab` هستند.

**فوکوس را در همان فراخوانی جابه‌جا کنید که آنچه نشان داده می‌شود را تغییر می‌دهد**، هرگز از یک اثر، که فقط پس از
کل دستهٔ رویدادها اجرا می‌شود:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

کادر گفتگو یا پنجره با `first_focus`، در نشانه‌گذاری یا به‌صورت آرگومان کلیدی، می‌گوید کدام کنترل نخست صفحه‌کلید را
می‌گیرد.

## برداشتن

`parent.remove(child)` فرزند و هر چه زیر آن است را برمی‌دارد (unmount)، `unmounting()` آن‌ها را اجرا می‌کند،
اثرهایشان را از بین می‌برد و اگر فوکوس درون آن‌ها بود آن را رها می‌کند. ویجت را می‌توان بعداً دوباره افزود.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## بستن پنجره‌ها و کادرهای گفتگو

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

هرگز کادر گفتگو یا پنجره را دستی از والدش برندارید: `close()` به هر کسی که منتظر آن است هم پاسخ می‌دهد و پنجرهٔ
بعدی را فعال می‌کند.

## آغاز کادرهای گفتگو از گرداننده‌ها

گرداننده‌ای که منتظر کادر گفتگو بماند برنامه را منجمد می‌کند: حلقه‌ای را در دست دارد که باید کادر گفتگو را رسم کند و
کلیدهایش را برساند. کار را با `spawn` آغاز کنید و برگردید:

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

`spawn` به برنامهٔ در حال اجرا نیاز دارد؛ روی ویجتی که به برنامه‌ای پیوسته نیست استثنا پرتاب می‌کند.
