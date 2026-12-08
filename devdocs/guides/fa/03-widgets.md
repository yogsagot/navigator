<!-- source: 80b88576cd08 -->
# ویجت‌ها

یک [`Widget`](../../reference/navkit/widget.md#widget) مستطیلی در یک درخت است. خانه‌های خودش را رسم می‌کند، ممکن است صفحه‌کلید را بگیرد و رویدادهای ماوسی را که به سوی او نشانه رفته‌اند دریافت می‌کند. هر چیزی روی صفحه، از قاب یک سطر پنل تا کل میزکار، یک ویجت است.

## هندسه

`x`، `y`، `width` و `height` واکنشی‌اند و **نسبت به والد** سنجیده می‌شوند. ریشه در مبدأ صفحه قرار دارد.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

برنامه در هر تغییر اندازه [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) را روی ریشه فرامی‌خواند. به طور پیش‌فرض یک ویجت کل ناحیه را می‌گیرد و آن را به فرزندانش می‌سپارد، و از هر ضلعی که پیوند دارد کنار می‌رود. پس **ویجتی که از Python جای‌گذاری می‌شود ضلع‌هایش را پیوند می‌دهد** به جای آنکه به آن‌ها مقدار بدهد، وگرنه نخستین چیدمان آن را به اندازهٔ والدش بزرگ می‌کند:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)، [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) و [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) کوتاه‌نوشت‌هایی برای [پیوندها](04-reactive.md) هستند؛ هر شکل دیگری یک `bind()` از آنِ خودتان است:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

در نشانه‌گذاری، هندسه به شکل ویژگی‌ها و `anchors:` نوشته می‌شود و همهٔ آن پیوندی است.

## رسم

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) ویجت را رسم می‌کند، اما فرزندانش را نه. [`Surface`](../../reference/navkit/screen.md#surface) دقیقاً خود ویجت را می‌پوشاند، پس از `0, 0` رسم کنید؛ به بیرون از آن نمی‌توان دست یافت.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) یک مستطیل را پر می‌کند.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) یک رشتهٔ متنی را رسم می‌کند و شمار خانه‌های به‌کاررفته را برمی‌گرداند.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) یک رشتهٔ متنی را با چند سبک رسم می‌کند که به شکل جفت‌های `(text, style)` داده می‌شوند.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) یک قاب می‌کشد.

**متن را با `draw_text`/`draw_runs` رسم کنید، هرگز خانه به خانه.** این دو، عبری و عربی، نویسه‌های پهن و نشانه‌های ترکیبی را چیدمان می‌کنند و روی صفحهٔ راست به چپ قرینه می‌کنند. عنوانی با یک حرف برجسته، یک فراخوانی `draw_runs` است:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

رنگ‌ها از برگهٔ سبک می‌آیند: `self.style` برای خود ویجت، `self.part_style("row", selected=True)` برای بخشی نام‌دار که ویجت رسم می‌کند ([برگه‌های سبک](06-stylesheets.md) را ببینید). [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) روی فرزندان رسم می‌کند، برای آرایه‌ای که باید بالای همه بنشیند.

## درخت

[`add(child)`](../../reference/navkit/widget.md#widgetadd) فرزند را به انتها می‌افزاید و آن را برمی‌گرداند؛ آخرین فرزند بالای همه است. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) آن را با هر چه زیرش است جدا می‌کند. `parent` و `children` همان‌اند که نامشان می‌گوید.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

می‌توان والد یک فرزند را در سازنده هم داد: `Label(parent=dialog)`.

## چرخهٔ عمر: `mounted()` و `unmounting()`

ویجت تا وقتی در درخت یک برنامه است *نصب‌شده* (mounted) است ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). [`mounted()`](../../reference/navkit/widget.md#widgetmounted) پس از پیوستن آن فراخوانده می‌شود (نخست والدها)؛ [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) درست پیش از رفتنش (نخست فرزندان). هر دو متدهای همگام ساده‌اند.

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

اثرها هم در `mounted()` ساخته می‌شوند؛ `remove()` آن‌ها را از میان برمی‌دارد ([مقدارهای واکنشی](04-reactive.md) را ببینید).

## فوکوس

کلیدها به [`Application.focused`](../../reference/navkit/application.md#applicationfocused) می‌روند. ویجتی که آن‌ها را می‌خواهد `can_focus = True` را تنظیم می‌کند و با [`focus()`](../../reference/navkit/widget.md#widgetfocus) صفحه‌کلید را می‌گیرد. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) در ترتیب Tab پیش می‌رود (ویجت‌های پیدا و فوکوس‌پذیر به ترتیب درخت).

کلید نخست به ویجت فوکوس‌دار می‌رود، سپس به یکایک نیاکانش، تا گرداننده‌ای `True` برگرداند. وقتی هیچ چیز فوکوس ندارد، تنها به ریشه می‌رسد.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` را در `__init__` یا با نشانه‌گذاری تنظیم کنید، هرگز به شکل یک صفت سادهٔ کلاس: چنین صفتی صفت واکنشی را می‌پوشاند.

## کلیدها و ماوس

`on_key` یک [`KeyEvent`](../../reference/navkit/events.md#keyevent) می‌گیرد: `name` کل کلید است (`"ctrl+shift+f6"`)، `matches()` با مشخصه‌ها مقایسه می‌کند، `char` متن تایپ‌شده است و `is_printable` می‌گوید آیا باید آن را درج کرد.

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

`on_mouse_click` یک [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) در **مختصات خود ویجت** می‌گیرد. این رویداد هر گزارش ماوس است، حرکت‌ها و چرخ هم، پس `action` و `button` را بررسی کنید. دوبار کلیک پس از فشردنش به شکل یک `DoubleClickEvent` (`on_double_click`) می‌رسد؛ چسباندن به شکل یک `PasteEvent` (`on_paste`) که مانند یک کلید به مسیر فوکوس عرضه می‌شود.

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

کلیدهایی که به فرمان‌ها بسته شده‌اند ابزاری بهتر از یک `on_key` طولانی‌اند؛ [رویدادها، فرمان‌ها و کلیدها](05-events-commands-keys.md) را ببینید.

## ویجت‌های modal و روکش‌ها

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ویجتی را به عنوان آخرین فرزند ریشه، بالای همه چیز، می‌افزاید. ویجتی با `modal = True` تا وقتی نصب‌شده است همهٔ ورودی را می‌گیرد: فوکوس درون آن می‌ماند، کلیک‌های بیرون از آن به هیچ جا نمی‌رسند و جدول کلیدهای خود برنامه کنار می‌رود. برداشتن آن فوکوس را بازمی‌گرداند.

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

کادرهای گفتگو، پنجره‌ها و منوها بر این پایه ساخته شده‌اند؛ `Dialog.execute()` در navml خودش را روکش می‌کند و هنگام بسته شدن پاسخ می‌دهد ([کادرهای گفتگو و کنترل‌ها](09-dialogs-and-controls.md)). هندسهٔ یک کادر گفتگو باید پیوندی باشد، به همان دلیلی که هندسهٔ این popup.

## مکان‌نما

مکان‌نمای پایانه تنها جایی نشان داده می‌شود که ویجتی در مسیر فوکوس آن را بخواهد. [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) مقدار `(x, y)` را در مختصات خود ویجت برمی‌گرداند، یا `None`. شکل آن ویژگی سبک [`caret`](../../reference/navkit/widget.md#widgetcaret) است.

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
