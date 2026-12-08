<!-- source: 720aa5a61f92 -->
# الأحداث والأوامر والمفاتيح

ينزل الإدخال إلى الويدجت (عنصر واجهة) الذي يملك التركيز، وتصعد أحداث الويدجت نفسه منه إلى الأعلى. الأمر حدث يطلبه المستخدم، بمفتاح أو من القائمة أو بزر، أينما كانت لوحة المفاتيح.

## الأحداث ومعالجاتها

[`Event`](../../reference/navkit/events.md#event) هو dataclass مجمَّد (frozen). يُشتق اسم معالجه من اسم الصنف: احذف `Event`، وحوّل الباقي إلى snake_case، وأضف `on_` في أوله.

| الحدث | المعالج |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (حدثك أنت) | `on_click` |
| `MakeDirectory` (أمر) | `on_make_directory` |

كل معالج هو `async def` ويعيد `True` حين يكون قد تولّى الحدث.

## إطلاق أحداثك الخاصة

صرّح عن الحدث، وأدرجه في `emits` الخاص بالويدجت، ثم أطلقه بـ [`emit()`](../../reference/navkit/widget.md#widgetemit). يذهب الحدث إلى الويدجت نفسه، ثم إلى كل سلف من أسلافه، ثم إلى التطبيق، ويتوقف عند أول معالج يعيد `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

يربط الترميز حدث ويدجت ابن بتابع (method) عبر معرّفه: `on_<id>_<event>` (انظر [لغة `.nml`](07-nml-syntax.md)).

## الأوامر

[`Command`](../../reference/navkit/commands.md#command) حدث له `title` من أجل القوائم وشريط المفاتيح. يُطلق من الويدجت الذي يملك التركيز نحو الخارج، لذا **ينفّذه أقرب ويدجت يملك المعالج**، أيًّا كان من ربط المفتاح.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## جداول المفاتيح

يربط `keys` في الويدجت مواصفات المفاتيح بالأوامر. حين يصل مفتاح إلى ويدجت على مسار التركيز، يُبحث في جدوله قبل `on_key` الخاص به. تندمج الجداول نزولًا في تسلسل الأصناف، ويغلب ربط الصنف الفرعي.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **مواصفات المفاتيح** بأحرف صغيرة، والمعدِّلات بالترتيب `ctrl+alt+shift+super`؛ المسافة تُكتب `space`، و`+` تُكتب `plus`. التسلسل (chord) مفاتيح يفصل بينها فراغ: `"ctrl+k b"`. المواصفة التي لا يمكن أن تطابق مفتاحًا تُرفض عند إنشاء الصنف.
- **الأمر الذي لا يعالجه أحد يكون معطّلًا**، ومفتاح الأمر المعطّل يمرّ كأنه غير مربوط.
- **أقرب معالج هو الذي يقرّر.** أعد تعريف [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) لتقول لماذا لا (عنصر القائمة أو عنصر شريط المفاتيح الرمادي يعرضه تلميحًا)؛ و[`enables()`](../../reference/navkit/widget.md#widgetenables) هو `not refusal(...)`.
- يعيد [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) القيمة `True`/`False` لأمر تبديل، فتعرضه القائمة بعلامة اختيار؛ و`None` لأي شيء آخر.
- اقرأ هذه من حالة تفاعلية: القوائم وشريط المفاتيح يسألونها في كل إطار.

في الترميز يكون الجدول كتلة `keys:` على الجذر:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## جدول التطبيق

يُستشار `Application.keys` قبل أي ويدجت، للمفاتيح التي يجب أن تعمل في كل مكان، و**يتنحّى ما دامت نافذة مشروطة (modal) مفتوحة**. يرى `on_key` الخاص بالتطبيق المفتاح بعد ذلك الجدول وقبل الويدجتات.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## تشغيل أمر من الشيفرة

يطلب [`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) أمرًا كأن مفتاحه ضُغط؛ وعناصر القوائم وأزرار شريط المفاتيح تستدعيه. ويجيب [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) و[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) عمّا تحتاج القائمة إلى عرضه.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## شريط المفاتيح

يُقرأ شريط مفاتيح Navigator من الروابط: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) هو كل مفتاح يطلب أمرًا من حيث توجد لوحة المفاتيح الآن، الأقرب أولًا. يكتب [`key_label()`](../../reference/navkit/commands.md#key_label) المفتاح للعرض، ويجد [`key_for()`](../../reference/navkit/commands.md#key_for) المفتاح الذي يشغّل أمرًا.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

لذا يعرض شريط المفاتيح *F3 View* كاملًا و*F4 Edit* رماديًا. أما المفاتيح التي يأخذها ويدجت دون جدول (مفتاح Space في قائمة، والأسهم في وضع ما) فتُعرض على شريط المفاتيح عبر [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) أزواجًا `(label, caption)`. كل تلميح مفتاح مكانه شريط المفاتيح، لا إطار النافذة أبدًا.
