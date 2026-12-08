<!-- source: 80b88576cd08 -->
# ویجٹس

[`Widget`](../../reference/navkit/widget.md#widget) درخت میں ایک مستطیل ہے۔ یہ اپنے خانے خود ڈرا کرتا ہے، کی بورڈ لے سکتا ہے، اور اپنی طرف بھیجے گئے ماؤس ایونٹس وصول کرتا ہے۔ اسکرین پر ہر چیز، پینل کی قطار کے فریم سے لے کر پورے ڈیسک ٹاپ تک، ایک ویجٹ ہے۔

## جیومیٹری

`x`، `y`، `width` اور `height` ری ایکٹو ہیں اور **پیرنٹ کے لحاظ سے** ہیں۔ روٹ اسکرین کے مبدا پر ہوتا ہے۔

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

ہر بار سائز بدلنے پر ایپلیکیشن روٹ پر [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) کال کرتی ہے۔ ڈیفالٹ طور پر ویجٹ پورا رقبہ لیتا ہے اور اسے اپنے چائلڈز کو دیتا ہے، اور ہر اس طرف کو نہیں چھیڑتا جس پر بائنڈنگ ہو۔ اس لیے **Python سے رکھا گیا ویجٹ اپنے اطراف کو بائنڈ کرتا ہے** بجائے انہیں ویلیو دینے کے، ورنہ پہلا لے آؤٹ اسے اس کے پیرنٹ جتنا بڑا کر دیتا ہے:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect)، [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) اور [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [بائنڈنگز](04-reactive.md) کے مختصر طریقے ہیں؛ کوئی اور شکل آپ کا اپنا `bind()` ہے:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

مارک اپ میں جیومیٹری پراپرٹیز اور `anchors:` کی شکل میں لکھی جاتی ہے، اور وہ ساری بائنڈ ہوتی ہے۔

## ڈرا کرنا

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) ویجٹ کو ڈرا کرتا ہے، اس کے چائلڈز کو نہیں۔ [`Surface`](../../reference/navkit/screen.md#surface) ٹھیک ویجٹ کے رقبے پر ہوتا ہے، اس لیے `0, 0` سے ڈرا کریں؛ باہر کی کسی چیز تک پہنچا نہیں جا سکتا۔

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ایک مستطیل بھرتا ہے۔
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) ایک سٹرنگ ڈرا کرتا ہے اور استعمال شدہ خانوں کی تعداد لوٹاتا ہے۔
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) ایک سٹرنگ کو کئی اسٹائلز میں ڈرا کرتا ہے، جو `(text, style)` جوڑوں کی شکل میں دیے جاتے ہیں۔
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) ایک فریم کھینچتا ہے۔

**متن کو `draw_text`/`draw_runs` سے ڈرا کریں، کبھی ایک ایک خانہ کر کے نہیں۔** یہ عبرانی اور عربی، چوڑے حروف اور جوڑنے والی علامات کو ترتیب دیتے ہیں، اور دائیں سے بائیں اسکرین پر آئینہ کرتے ہیں۔ نمایاں حرف والا کیپشن ایک ہی `draw_runs` کال ہے:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

رنگ اسٹائل شیٹ سے آتے ہیں: ویجٹ کے لیے `self.style`، اور اس کے ڈرا کیے جانے والے کسی نام والے حصے (part) کے لیے `self.part_style("row", selected=True)` (دیکھیں [اسٹائل شیٹس](06-stylesheets.md))۔ [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) چائلڈز کے اوپر ڈرا کرتا ہے، اس سجاوٹ کے لیے جسے سب سے اوپر ہونا ہو۔

## درخت

[`add(child)`](../../reference/navkit/widget.md#widgetadd) چائلڈ کو آخر میں جوڑتا ہے اور اسے لوٹاتا ہے؛ آخری چائلڈ سب سے اوپر ہوتا ہے۔ [`remove(child)`](../../reference/navkit/widget.md#widgetremove) اسے اور اس کے نیچے کی ہر چیز کو الگ کر دیتا ہے۔ `parent` اور `children` وہی ہیں جو ان کے نام کہتے ہیں۔

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

چائلڈ کو اس کا پیرنٹ کنسٹرکٹر میں بھی دیا جا سکتا ہے: `Label(parent=dialog)`۔

## لائف سائیکل: `mounted()` اور `unmounting()`

ویجٹ اس وقت تک *ماؤنٹ* رہتا ہے جب تک وہ کسی ایپلیکیشن کے درخت میں ہو ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted))۔ [`mounted()`](../../reference/navkit/widget.md#widgetmounted) اس کے شامل ہوتے ہی کال ہوتا ہے (پہلے پیرنٹس)؛ [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) اس کے نکلنے سے ذرا پہلے (پہلے چائلڈز)۔ دونوں سادہ synchronous میتھڈز ہیں۔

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

ایفیکٹس بھی `mounted()` میں بنائے جاتے ہیں؛ `remove()` انہیں ختم کر دیتا ہے (دیکھیں [ری ایکٹو ویلیوز](04-reactive.md))۔

## فوکس

کلیدیں [`Application.focused`](../../reference/navkit/application.md#applicationfocused) کو جاتی ہیں۔ جو ویجٹ انہیں چاہتا ہو وہ `can_focus = True` سیٹ کرتا ہے اور [`focus()`](../../reference/navkit/widget.md#widgetfocus) سے کی بورڈ لیتا ہے۔ [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) ٹیب ترتیب میں آگے بڑھتا ہے (درخت کی ترتیب میں نظر آنے والے، فوکس لے سکنے والے ویجٹس)۔

کلید پہلے فوکس والے ویجٹ کو جاتی ہے، پھر ایک ایک کر کے اس کے اجداد کو، یہاں تک کہ کوئی ہینڈلر `True` لوٹائے۔ جب کسی چیز پر فوکس نہ ہو تو یہ صرف روٹ تک پہنچتی ہے۔

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` کو `__init__` میں یا مارک اپ سے سیٹ کریں، کبھی سادہ کلاس ایٹریبیوٹ کے طور پر نہیں: وہ ری ایکٹو ایٹریبیوٹ کو چھپا دے گا۔

## کلیدیں اور ماؤس

`on_key` کو ایک [`KeyEvent`](../../reference/navkit/events.md#keyevent) ملتا ہے: `name` پوری کلید ہے (`"ctrl+shift+f6"`)، `matches()` اسپیکس سے موازنہ کرتا ہے، `char` ٹائپ کیا گیا متن ہے، `is_printable` بتاتا ہے کہ اسے داخل کرنا ہے یا نہیں۔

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

`on_mouse_click` کو ایک [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **ویجٹ کے اپنے کوآرڈینیٹس** میں ملتا ہے۔ یہ ماؤس کی ہر رپورٹ ہے، حرکت اور وہیل سمیت، اس لیے `action` اور `button` جانچیں۔ ڈبل کلک اپنے پریس کے بعد `DoubleClickEvent` (`on_double_click`) کی شکل میں آتا ہے؛ پیسٹ `PasteEvent` (`on_paste`) کی شکل میں، جو کلید کی طرح فوکس کے راستے کو پیش کیا جاتا ہے۔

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

کمانڈز سے بندھی کلیدیں لمبے `on_key` سے بہتر اوزار ہیں؛ دیکھیں [ایونٹس، کمانڈز اور کلیدیں](05-events-commands-keys.md)۔

## موڈل ویجٹس اور اوورلیز

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ویجٹ کو روٹ کے آخری چائلڈ کے طور پر، ہر چیز کے اوپر، شامل کرتا ہے۔ `modal = True` والا ویجٹ ماؤنٹ رہنے تک سارا ان پٹ لیتا ہے: فوکس اس کے اندر رہتا ہے، اس کے باہر کے کلک کہیں نہیں پہنچتے، اور ایپلیکیشن کا اپنا کلیدی جدول ایک طرف ہٹ جاتا ہے۔ اسے ہٹانے سے فوکس واپس مل جاتا ہے۔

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

ڈائیلاگ باکس، ونڈوز اور مینو اسی پر بنے ہیں؛ navml کا `Dialog.execute()` خود کو اوورلے کرتا ہے اور بند ہونے پر جواب دیتا ہے ([ڈائیلاگ باکس اور کنٹرولز](09-dialogs-and-controls.md))۔ ڈائیلاگ باکس کی جیومیٹری بھی اسی وجہ سے بائنڈ ہونی چاہیے جس وجہ سے یہاں پاپ اپ کی۔

## کرسر

ٹرمینل کا کرسر صرف وہاں دکھایا جاتا ہے جہاں فوکس کے راستے پر موجود کوئی ویجٹ اسے مانگے۔ [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) ویجٹ کے اپنے کوآرڈینیٹس میں `(x, y)` لوٹاتا ہے، یا `None`۔ اس کی شکل [`caret`](../../reference/navkit/widget.md#widgetcaret) اسٹائل پراپرٹی ہے۔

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
