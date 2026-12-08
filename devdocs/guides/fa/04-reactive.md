<!-- source: 6222934c4d1d -->
# مقدارهای واکنشی

یک صفت واکنشی مانند صفتی ساده به نظر می‌رسد، اما به یاد دارد چه کسی آن را خوانده است. آن را تغییر دهید، و هر چه از آن به دست آمده کهنه می‌شود؛ ویجت‌هایی که آن را رسم کرده‌اند بازرسم می‌شوند. همهٔ این‌ها در [`navkit.reactive`](../../reference/navkit/reactive.md) جای دارد.

| اعلان | چیست |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | یک منبع: مقداری که شما می‌دهید |
| [`computed`](../../reference/navkit/reactive.md#computed) | مقداری به دست آمده از مقدارهای دیگر که اگر پس از تغییر آن‌ها خوانده شود، دوباره محاسبه می‌شود |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | صفت واکنشیِ *یک نمونه* که یک عبارت را دنبال می‌کند |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | یک اثر جانبی که پس از تغییر ورودی‌هایش دوباره اجرا می‌شود |

## `reactive` و `computed`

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

هر شیئی که `__dict__` داشته باشد می‌تواند آن‌ها را داشته باشد؛ روی یک [`Widget`](../../reference/navkit/widget.md#widget)، تغییر هر صفت واکنشی بازرسم می‌خواهد. مقدار پیش‌فرض تغییرپذیر را با `factory=` بدهید: `entries: list = reactive(factory=list)`.

**هر نوشتن با annotation سنجیده می‌شود.** `count: int = reactive(0)` یک `str` را با [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (یک `TypeError`) رد می‌کند. برای چشم‌پوشی از این بررسی، annotation را `Any` بگذارید یا اصلاً annotation ننویسید.

## مجموعه‌ها باید جایگزین شوند

تغییر وقتی دیده می‌شود که به صفت مقداری *متفاوت* داده شود. تغییر دادن یک لیست در جا و دوباره دادن آن به صفت هیچ چیز را تغییر نمی‌دهد.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## مقدار محاسبه‌شده نمی‌تواند بنویسد

مقدار محاسبه‌شده خالص است: ممکن است هر لحظه دوباره اجرا شود، حتی در میانهٔ یک رسم. مقدار دادن به یک صفت واکنشی از درون آن [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) پرتاب می‌کند. برای این کار از یک اثر استفاده کنید.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## پیوندها

`obj.attr = bind(lambda obj: ...)` صفت یک نمونه را وادار می‌کند یک عبارت را دنبال کند. عبارت، شیئی را می‌گیرد که صاحب صفت است؛ به شکل تنبل اجرا می‌شود و تنها وقتی دوباره اجرا می‌شود که چیزی که خوانده تغییر کرده باشد. عبارت‌های ویژگی در نشانه‌گذاری به همین کامپایل می‌شوند.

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

- **مقدار دادن روی پیوندی زنده استثنا پرتاب می‌کند.** نخست `unbind()` کنید، یا برای جایگزینی آن `bind()` دیگری بدهید.
- [`unbind()`](../../reference/navkit/reactive.md#unbind)، [`is_bound()`](../../reference/navkit/reactive.md#is_bound) و [`peek()`](../../reference/navkit/reactive.md#peek) صفت را با صفت کلاس آن (`Widget.width`) نام می‌برند، نه با یک رشتهٔ متنی.
- `bind()` روی صفتی که واکنشی نیست تنها ذخیره می‌شود: چیزی دنبال نمی‌شود. repr آن، `<unassigned binding ...>`، این را آشکار می‌کند.
- ویژگی ویجتی که خود ویجت آن را جابه‌جا می‌کند، مانند `path` یک پنل، نمی‌تواند پیوندی باشد: با حرکت کاربر به آن مقدار داده می‌شود. به جای آن یک مقدار آغازین به آن بدهید.

## اثرها

یک اثر یک بار بی‌درنگ اجرا می‌شود (و این‌گونه می‌فهمد چه چیزهایی را می‌خواند)، سپس هر بار که یکی از آن مقدارها تغییر کند دوباره. اثر **پس از دستهٔ رویدادها و پیش از رسم** اجرا می‌شود، هرگز در میانهٔ یک گرداننده. می‌تواند مقدار بدهد، دیسک را از راه یک رشته بخواند یا هر کار دیگری بکند.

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

**اثرها جایشان در `mounted()` است** برای هر ویجتی که ممکن است برداشته و دوباره گذاشته شود: [`remove()`](../../reference/navkit/widget.md#widgetremove) اثرهای کل زیردرخت را از میان برمی‌دارد، و ویجتی که دوباره گذاشته شود دوباره نصب می‌شود. `effect()` یک handle برمی‌گرداند که `dispose()` آن اثر را زودتر متوقف می‌کند.

با [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) مقداری را درون یک اثر بخوانید بی‌آنکه به آن وابسته شوید؛ معمولاً همان صفتی که اثر در شرف مقدار دادن به آن است.

## آزمون بدون برنامه

وقتی حلقه‌ای در حال اجرا نیست، هیچ چیز اثرهای در صف را اجرا نمی‌کند. آزمونی که مدلی را مستقیم تغییر می‌دهد، پیش از بررسی [`settle()`](../../reference/navigator/testing.md#settle) را فرامی‌خواند.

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
