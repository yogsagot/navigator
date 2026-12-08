<!-- source: 720aa5a61f92 -->
# رویدادها، فرمان‌ها و کلیدها

ورودی به سمت پایین تا ویجتِ دارای فوکوس می‌رود؛ رویدادهای خودِ یک ویجت از آن به سمت بالا می‌روند. فرمان رویدادی است که کاربر با کلید، منو یا دکمه درخواست می‌کند، هر جا که صفحه‌کلید باشد.

## رویدادها و گرداننده‌هایشان

یک [`Event`](../../reference/navkit/events.md#event) یک dataclass تغییرناپذیر (frozen) است. نام گردانندهٔ آن از نام کلاس به دست می‌آید: `Event` را حذف کنید، باقی را به snake_case درآورید و `on_` را به ابتدای آن بیفزایید.

| رویداد | گرداننده |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (رویداد خودتان) | `on_click` |
| `MakeDirectory` (یک فرمان) | `on_make_directory` |

هر گرداننده `async def` است و وقتی رویداد را رسیدگی کرده باشد `True` برمی‌گرداند.

## فرستادن رویدادهای خودتان

رویداد را تعریف کنید، آن را در `emits` ویجت فهرست کنید و با [`emit()`](../../reference/navkit/widget.md#widgetemit) بفرستید. رویداد ابتدا به خودِ ویجت می‌رسد، سپس به هر یک از نیاکانش و در آخر به برنامه، و در نخستین گرداننده‌ای که `True` برگرداند متوقف می‌شود.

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

نشانه‌گذاری، رویداد یک فرزند را از راه شناسه‌اش (id) به یک متد وصل می‌کند: `on_<id>_<event>` (ببینید [زبان `.nml`](07-nml-syntax.md)).

## فرمان‌ها

یک [`Command`](../../reference/navkit/commands.md#command) رویدادی است با یک `title` برای منوها و نوار کلیدها. این رویداد از ویجتِ دارای فوکوس به سمت بیرون فرستاده می‌شود، پس **نزدیک‌ترین ویجتی که گرداننده را دارد آن را اجرا می‌کند**، هر کس که کلید را تعریف کرده باشد.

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

## جدول‌های کلیدها

`keys` یک ویجت، مشخصه‌های کلید را به فرمان‌ها نگاشت می‌کند. وقتی کلیدی به ویجتی در مسیر فوکوس می‌رسد، پیش از `on_key` آن ویجت در جدولش جستجو می‌شود. جدول‌ها در طول سلسله‌مراتب کلاس‌ها با هم ادغام می‌شوند و پیوندِ زیرکلاس برنده است.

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

- **مشخصه‌های کلید** با حروف کوچک نوشته می‌شوند و کلیدهای تغییردهنده به ترتیب `ctrl+alt+shift+super` می‌آیند؛ فاصله `space` است و `+` می‌شود `plus`. یک ترکیب چندمرحله‌ای (chord) کلیدهایی است که با یک فاصله از هم جدا شده‌اند: `"ctrl+k b"`. مشخصه‌ای که با هیچ کلیدی جور درنمی‌آید هنگام ساخته شدن کلاس رد می‌شود.
- **فرمانی که هیچ‌کس آن را رسیدگی نکند غیرفعال است**، و کلیدِ یک فرمان غیرفعال چنان رد می‌شود که گویی به چیزی بسته نشده است.
- **نزدیک‌ترین گرداننده تصمیم می‌گیرد.** برای گفتن علتِ «نه»، [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) را بازنویسی کنید (یک گزینهٔ منو یا دکمهٔ نوار کلیدهای خاکستری آن را به‌صورت راهنمای ابزار نشان می‌دهد)؛ [`enables()`](../../reference/navkit/widget.md#widgetenables) همان `not refusal(...)` است.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) برای یک گزینهٔ دوحالته `True`/`False` برمی‌گرداند که منو آن را به شکل تیک نشان می‌دهد؛ و برای هر چیز دیگر `None`.
- این‌ها را از حالت واکنشی بخوانید: منوها و نوار کلیدها در هر فریم از آن‌ها می‌پرسند.

در نشانه‌گذاری، جدول یک بلوک `keys:` روی ریشه است:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## جدول برنامه

`Application.keys` پیش از هر ویجتی بررسی می‌شود، برای کلیدهایی که باید همه‌جا کار کنند، و **تا وقتی یک پنجرهٔ مودال باز است کنار می‌ایستد**. `on_key` خودِ برنامه کلید را پس از این جدول و پیش از ویجت‌ها می‌بیند.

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

## اجرای فرمان از کد

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) فرمانی را درخواست می‌کند، گویی کلیدش فشرده شده باشد؛ گزینه‌های منو و دکمه‌های نوار کلیدها آن را فرا می‌خوانند. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) و [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) به آنچه منو برای نمایش لازم دارد پاسخ می‌دهند.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## نوار کلیدها

نوار کلیدهای Navigator از روی پیوندها خوانده می‌شود: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) همهٔ کلیدهایی است که از جایی که اکنون صفحه‌کلید هست فرمانی را درخواست می‌کنند، نزدیک‌ترین در ابتدا. [`key_label()`](../../reference/navkit/commands.md#key_label) کلیدی را برای نمایش می‌نویسد و [`key_for()`](../../reference/navkit/commands.md#key_for) کلیدی را که فرمانی را اجرا می‌کند پیدا می‌کند.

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

بنابراین نوار کلیدها *F3 View* را کامل و *F4 Edit* را خاکستری نشان می‌دهد. کلیدهایی که یک ویجت بدون جدول می‌گیرد (Space در یک فهرست، پیکان‌ها در یک حالت) را [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) به‌صورت جفت‌های `(label, caption)` به نوار کلیدها پیشنهاد می‌دهد. جای هر راهنمای کلید روی نوار کلیدهاست، هرگز در قاب یک پنجره نیست.
