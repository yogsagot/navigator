<!-- source: 5d5c54aadec6 -->
# الويدجتات من Python

كل ما يفعله الترميز يمكن فعله في Python: فالترميز لا يولّد إلا Python. تبني هذه الصفحة الويدجتات وتغيّرها وتربطها وتجدها وتضع التركيز عليها وتزيلها في الشيفرة، وتختم بالقواعد التي تلسع.

## الإنشاء

كل [`Widget`](../../reference/navkit/widget.md#widget) يأخذ أبعاده وموضعه و`parent` كوسائط مسماة. والمكوّن يأخذ أيضا كل خاصية يعلنها:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

كل ابن يبنيه ترميز المكوّن موجود بالفعل بعد المُنشئ: `dialog.ok`، `dialog.cancel`، `host.entry`.

## الإضافة والتموضع

يُلحق `parent.add(child)` (أو `parent=` في المُنشئ) ويدجتا. وإذا أُضيف إلى ويدجت معروض بالفعل على الشاشة، فإنه يُخطَّط ويُركَّب فورا.

الأب من نوع `Widget` العادي يخطّط أبناءه داخل حجمه هو، ما لم يكن أحد الأطراف **مربوطا**. لتضع ابنا بنفسك، اربطه:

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

أبناء مكوّن مبني بالترميز (`Dialog`، `Window`) يحتفظون بما أُعطي لهم: المكوّن لا يخطّط أبناءه أبدا.

## ويدجت خاص بك، يعمل بلا شاشة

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

- كل معالج `on_*` هو `async def`؛ والمعالج المتزامن يُرفض عند إنشاء الصنف.
- يعيد المعالج True حين يستهلك الحدث.
- السمة التفاعلية المكتوبة في أي مكان تعيد رسم كل ما قرأها.

## تغيير الخصائص

أسند قيمة إلى سمة تفاعلية فيتبعها كل ما يقرؤها. هناك أمران يُرفضان أو يفوتان:

- **الإسناد فوق ربط حي يرفع استثناء.** فُكّ ربطه بـ `unbind()` أولا.
- **المجموعة يجب أن تُستبدل، لا أن تُعدَّل**، كي تُحسب متغيرة: `w.items = [*w.items, "new"]`، ولا `w.items.append("new")` أبدا.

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

يسمّي `unbind()` السمة بإعلانها (`Widget.width`، `Label.text`)، لا بسلسلة نصية.

الربط **المتنازل** (yielding) قيمة افتراضية يستبدلها الإسناد العادي بدلا من أن يُرفض. والعناوين المترجمة في الترميز مربوطة بهذه الطريقة، ولهذا ينجح `dialog.ok.text = "~S~ave"` فوق `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

مظهر الويدجت يُكتب بـ `inline_style` أو `merge_style()`؛ أما `style` الخاص به فقيمة محسوبة ولا يمكن الإسناد إليها.

## التأثيرات مكانها `mounted()`

يشغّل [`effect`](../../reference/navkit/reactive.md#effect) دالة الآن ثم من جديد كلما تغيّر ما قرأته. إزالة الويدجت تتخلص من تأثيراته، ولذا فالويدجت الذي يمكن إزالته وإعادته (كل مربع حوار، وكل نافذة) يعلن تأثيراته في [`mounted()`](../../reference/navkit/widget.md#widgetmounted)، الذي يعمل عند كل إلحاق. وحرّر كل ما هو خارج الرسم البياني التفاعلي (مؤقِّت، عملية) في [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

خارج حلقة تعمل، استدعِ `settle()` من `navigator.testing` بين التغيير وقراءة ما فعله التأثير.

## إيجاد الويدجتات

لا توجد لغة استعلام؛ فالشجرة سمات عادية.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| للوصول إلى | استخدم |
|---|---|
| ابن في الترميز | `id` الخاص به كسمة: `dialog.ok`، `field.entry` |
| الشجرة | `widget.children`، `widget.parent` |
| التطبيق | `widget.application` (None حتى الإلحاق) |
| ما لديه لوحة المفاتيح | `app.focused` |
| مربع الحوار أو القائمة في الأعلى | `app.modal` |
| النوافذ | `desktop.windows()`، `desktop.active_window` |
| عناصر تحكم مربع الحوار | `dialog.controls()` |

`Widget.name` هو ما يطابقه المحدِّد `#name` في ورقة الأنماط؛ وهو ليس معرّفا (id).

## التركيز

يعطي [`focus()`](../../reference/navkit/widget.md#widgetfocus) الويدجت لوحة المفاتيح ويجيب هل استطاع ذلك: يجب أن يكون له `can_focus`، وأن يكون مرئيا، وغير معطَّل، وملحَقا، وداخل مربع الحوار الذي في الأعلى إن وُجد. و`app.focus_next()` و`app.focus_next(reverse=True)` هما Tab وShift+Tab.

**انقل التركيز في الاستدعاء نفسه الذي يغيّر ما يُعرض**، لا من تأثير أبدا، فالتأثير لا يعمل إلا بعد دفعة الأحداث كلها:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

يحدد مربع الحوار أو النافذة عنصر التحكم الذي يأخذ لوحة المفاتيح أولا بـ `first_focus`، في الترميز أو كوسيط مسمّى.

## الإزالة

يلغي `parent.remove(child)` تركيب الابن وكل ما تحته، ويشغّل `unmounting()` لكل منها، ويتخلص من تأثيراتها، ويُسقط التركيز إن كان بداخلها. ويمكن إضافة الويدجت من جديد لاحقا.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## إغلاق النوافذ ومربعات الحوار

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

لا تُزِل مربع حوار أو نافذة من أبيه يدويا أبدا: فـ `close()` يجيب أيضا من ينتظره وينشّط النافذة التالية.

## بدء مربعات الحوار من المعالجات

المعالج الذي ينتظر مربع حوار يجمّد البرنامج: فهو يمسك الحلقة التي سترسم مربع الحوار وتوصل إليه مفاتيحه. ابدأ العمل بـ `spawn` وعُد:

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

يحتاج `spawn` إلى تطبيق يعمل؛ ويرفع استثناء على ويدجت غير ملحَق بتطبيق.
