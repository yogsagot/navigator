<!-- source: 80b88576cd08 -->
# الويدجتات

[`Widget`](../../reference/navkit/widget.md#widget) مستطيل في شجرة. يرسم خلاياه بنفسه، وقد يأخذ لوحة المفاتيح، ويستقبل أحداث الفأرة الموجّهة إليه. كل ما على الشاشة ويدجت، من إطار صف في اللوحة إلى سطح المكتب كله.

## الهندسة

`x` و`y` و`width` و`height` تفاعلية و**نسبية إلى الأب**. ويقع الجذر عند أصل الشاشة.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

يستدعي التطبيق [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) على الجذر عند كل تغيير للحجم. وافتراضيا يأخذ الويدجت المساحة كلها ويسلّمها إلى أبنائه، متجنبا كل جانب يحمل ربطا. لذلك **الويدجت الذي يوضع من Python يربط جوانبه** بدلا من أن يسند إليها قيما، وإلا جعله أول تخطيط بحجم أبيه:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect) و[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) و[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) اختصارات لـ[الربط](04-reactive.md)؛ وأي شكل آخر يكون `bind()` تكتبه بنفسك:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

في الترميز تُكتب الهندسة خصائصَ و`anchors:`، وكلها مربوطة.

## الرسم

يرسم [`render(surface)`](../../reference/navkit/widget.md#widgetrender) الويدجت دون أبنائه. و[`Surface`](../../reference/navkit/screen.md#surface) يغطي الويدجت بالضبط، فارسم بدءا من `0, 0`؛ ولا يمكن بلوغ شيء خارجه.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) يملأ مستطيلا.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) يرسم سلسلة نصية واحدة ويعيد عدد الخلايا المستخدمة.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) يرسم سلسلة نصية واحدة بعدة أنماط، تُعطى أزواجا `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) يرسم إطارا.

**ارسم النص بـ`draw_text`/`draw_runs`، لا خلية خلية أبدا.** فهما يرتّبان العبرية والعربية، والمحارف العريضة والعلامات المركّبة، ويعكسان الاتجاه على شاشة من اليمين إلى اليسار. والعنوان الذي فيه حرف مميَّز استدعاء `draw_runs` واحد:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

الألوان تأتي من ورقة الأنماط: `self.style` للويدجت، و`self.part_style("row", selected=True)` لجزء مسمّى يرسمه (انظر [أوراق الأنماط](06-stylesheets.md)). ويرسم [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) فوق الأبناء، للزخرفة التي يجب أن تكون في الأعلى.

## الشجرة

يُلحق [`add(child)`](../../reference/navkit/widget.md#widgetadd) الابن ويعيده؛ والابن الأخير في الأعلى. ويفصل [`remove(child)`](../../reference/navkit/widget.md#widgetremove) الابن وكل ما تحته. و`parent` و`children` هما ما يدل عليه اسماهما.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

يمكن أيضا أن يُعطى الابن أباه في المُنشئ: `Label(parent=dialog)`.

## دورة الحياة: `mounted()` و`unmounting()`

يكون الويدجت *مركَّبا* ما دام في شجرة تطبيق ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). ويُستدعى [`mounted()`](../../reference/navkit/widget.md#widgetmounted) بمجرد انضمامه (الآباء أولا)، و[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) قبيل مغادرته (الأبناء أولا). وكلاهما تابع متزامن عادي.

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

تُنشأ التأثيرات في `mounted()` كذلك، ويتخلص منها `remove()` (انظر [القيم التفاعلية](04-reactive.md)).

## التركيز

تذهب المفاتيح إلى [`Application.focused`](../../reference/navkit/application.md#applicationfocused). والويدجت الذي يريدها يضبط `can_focus = True` ويأخذ لوحة المفاتيح بـ[`focus()`](../../reference/navkit/widget.md#widgetfocus). وينقل [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) التركيز على ترتيب Tab (الويدجتات المرئية القابلة للتركيز بترتيب الشجرة).

يذهب المفتاح أولا إلى الويدجت الذي في التركيز، ثم إلى كل واحد من أسلافه، حتى يعيد معالج `True`. وإذا لم يكن شيء في التركيز فلا يصل إلا إلى الجذر.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

اضبط `can_focus` في `__init__` أو بالترميز، لا سمةَ صنف عادية أبدا: فذلك يحجب السمة التفاعلية.

## المفاتيح والفأرة

يتلقى `on_key` حدثا [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` هو المفتاح كاملا (`"ctrl+shift+f6"`)، و`matches()` يقارن بالمواصفات، و`char` هو النص المكتوب، و`is_printable` يقول هل يُدرج.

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

يتلقى `on_mouse_click` حدثا [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) في **إحداثيات الويدجت نفسه**. وهو كل تقرير من الفأرة، بما فيه الحركة والعجلة، فتحقّق من `action` و`button`. والنقرة المزدوجة تصل `DoubleClickEvent` (`on_double_click`) بعد ضغطتها، واللصق `PasteEvent` (`on_paste`)، ويُعرض على مسار التركيز كما يُعرض المفتاح.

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

المفاتيح المربوطة بأوامر أداة أفضل من `on_key` طويل؛ انظر [الأحداث والأوامر والمفاتيح](05-events-commands-keys.md).

## الويدجتات المشروطة (modal) والطبقات العلوية

يضيف [`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ويدجتا ابنا أخيرا للجذر، فوق كل شيء. والويدجت ذو `modal = True` يأخذ كل الإدخال ما دام مركَّبا: يبقى التركيز داخله، ولا تصل النقرات خارجه إلى شيء، ويتنحّى جدول مفاتيح التطبيق نفسه. وإزالته تعيد التركيز.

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

مربعات الحوار والنوافذ والقوائم مبنية على هذا؛ فـ`Dialog.execute()` في navml يضع نفسه طبقة علوية ويجيب عند إغلاقه ([مربعات الحوار وعناصر التحكم](09-dialogs-and-controls.md)). ويجب أن تكون هندسة مربع الحوار مربوطة للسبب نفسه الذي رُبطت به هندسة النافذة المنبثقة هنا.

## المؤشر

لا يظهر مؤشر الطرفية إلا حيث يطلبه ويدجت على مسار التركيز. ويعيد [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) الزوج `(x, y)` في إحداثيات الويدجت نفسه، أو `None`. وشكله هو خاصية النمط [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
