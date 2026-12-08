<!-- source: 6222934c4d1d -->
# القيم التفاعلية

تبدو السمة التفاعلية سمة عادية، لكنها تتذكر من قرأها. غيِّرها، فيصير كل ما اشتُق منها قديما، وتعيد الويدجتات التي رسمتها الرسم. وكل ذلك موجود في [`navkit.reactive`](../../reference/navkit/reactive.md).

| التصريح | ما هو |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | مصدر: قيمة تسندها أنت |
| [`computed`](../../reference/navkit/reactive.md#computed) | قيمة مشتقة من غيرها، يُعاد حسابها عند قراءتها بعد تغيّر تلك |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | سمة تفاعلية *لنسخة واحدة* تتبع تعبيرا |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | تأثير جانبي يُعاد تشغيله بعد تغيّر مدخلاته |

## `reactive` و`computed`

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

أي كائن له `__dict__` يمكن أن يحملها؛ وعلى [`Widget`](../../reference/navkit/widget.md#widget) يطلب أي تغيير في أي سمة تفاعلية إعادة الرسم. أعطِ القيمة الافتراضية القابلة للتغيير بـ`factory=`: `entries: list = reactive(factory=list)`.

**تُفحص الكتابة مقابل التعليق التوضيحي للنوع.** يرفض `count: int = reactive(0)` قيمة `str` برفع [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (وهو `TypeError`). علِّق بالنوع `Any`، أو لا تعلِّق إطلاقا، لتخطي الفحص.

## المجموعات يجب أن تُستبدل

لا يُلاحَظ التغيير إلا حين يُسند إلى السمة قيمة *مختلفة*. وتعديل قائمة في مكانها ثم إسنادها من جديد لا يغيّر شيئا.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## القيمة المحسوبة لا تكتب

القيمة المحسوبة نقية: قد يُعاد تشغيلها في أي لحظة، حتى في منتصف الرسم. وإسناد سمة تفاعلية من داخلها يرفع [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). استخدم تأثيرا لذلك.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## الربط

`obj.attr = bind(lambda obj: ...)` يجعل سمة نسخة واحدة تتبع تعبيرا. ويتلقى التعبير الكائن الذي يملك السمة؛ ويعمل بكسل، ولا يُعاد تشغيله إلا حين يتغير شيء قرأه. وإلى هذا تُترجَم تعبيرات الخصائص في الترميز.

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

- **إسناد قيمة فوق ربط حي يرفع استثناء.** استدعِ `unbind()` أولا، أو أسنِد `bind()` آخر ليحل محله.
- تسمّي [`unbind()`](../../reference/navkit/reactive.md#unbind) و[`is_bound()`](../../reference/navkit/reactive.md#is_bound) و[`peek()`](../../reference/navkit/reactive.md#peek) السمة بسمة صنفها (`Widget.width`)، لا بسلسلة نصية.
- `bind()` على سمة غير تفاعلية يُخزَّن فحسب: فلا شيء يتبع. ويكشف ذلك تمثيله `<unassigned binding ...>`.
- خاصية الويدجت التي يتنقل فيها الويدجت نفسه، مثل `path` في اللوحة، لا يمكن ربطها: فهي تُسند كلما تحرك المستخدم. أعطها قيمة ابتدائية بدلا من ذلك.

## التأثيرات

يعمل التأثير مرة فورا (وبذلك يعرف ما يقرؤه)، ثم مرة أخرى بعد تغيّر أي من تلك القيم. ويعمل **بعد دفعة الأحداث، وقبل الرسم**، ولا يعمل أبدا في منتصف معالج. ويجوز له أن يسند القيم، أو يقرأ القرص عبر خيط، أو أي شيء آخر.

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

**التأثيرات مكانها `mounted()`** لأي ويدجت يمكن أن يُزال ثم يُعاد: يتخلص [`remove()`](../../reference/navkit/widget.md#widgetremove) من تأثيرات الشجرة الفرعية كلها، والويدجت المعاد يُركَّب من جديد. ويعيد `effect()` مقبضا يوقفه `dispose()` مبكرا.

استخدم [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) لقراءة قيمة داخل تأثير دون الاعتماد عليها، وهي عادة السمة التي يوشك التأثير أن يسندها.

## الاختبار دون تطبيق

إذا لم تكن هناك حلقة تعمل، فلا شيء ينفِّذ التأثيرات المنتظرة في الطابور. والاختبار الذي يغيّر نموذجا مباشرة يستدعي [`settle()`](../../reference/navigator/testing.md#settle) قبل التحقق.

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
