<!-- source: 720aa5a61f92 -->
# ایونٹس، کمانڈز اور کلیدیں

ان پٹ نیچے کی طرف اس ویجٹ (widget) تک جاتا ہے جس پر فوکس ہو؛ کسی ویجٹ کے اپنے ایونٹس اس سے اوپر کی طرف جاتے ہیں۔ کمانڈ وہ ایونٹ ہے جو صارف کلید، مینو یا بٹن کے ذریعے مانگتا ہے، کی بورڈ جہاں بھی ہو۔

## ایونٹس اور ان کے ہینڈلر

[`Event`](../../reference/navkit/events.md#event) ایک منجمد (frozen) dataclass ہے۔ اس کے ہینڈلر کا نام کلاس کے نام سے بنتا ہے: `Event` ہٹا دیں، باقی کو snake_case میں لکھیں، اور شروع میں `on_` لگا دیں۔

| ایونٹ | ہینڈلر |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (آپ کا اپنا) | `on_click` |
| `MakeDirectory` (ایک کمانڈ) | `on_make_directory` |

ہر ہینڈلر `async def` ہوتا ہے اور جب ایونٹ سنبھال لے تو `True` واپس کرتا ہے۔

## اپنے ایونٹس بھیجنا

ایونٹ کا اعلان کریں، اسے ویجٹ کے `emits` میں درج کریں، اور [`emit()`](../../reference/navkit/widget.md#widgetemit) سے بھیجیں۔ ایونٹ پہلے خود ویجٹ کو جاتا ہے، پھر اس کے ہر آباؤ اجداد (ancestor) کو، پھر ایپلیکیشن کو، اور اس پہلے ہینڈلر پر رک جاتا ہے جو `True` واپس کرے۔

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

مارک اپ کسی چائلڈ کے ایونٹ کو اس کی id کے ذریعے کسی میتھڈ سے جوڑتا ہے: `on_<id>_<event>` (دیکھیں [`.nml` لینگویج](07-nml-syntax.md))۔

## کمانڈز

[`Command`](../../reference/navkit/commands.md#command) ایک ایونٹ ہے جس کا مینو اور کلیدی پٹی کے لیے `title` ہوتا ہے۔ یہ فوکس والے ویجٹ سے باہر کی طرف بھیجا جاتا ہے، اس لیے **ہینڈلر رکھنے والا قریب ترین ویجٹ اسے چلاتا ہے**، کلید کسی نے بھی بائنڈ کی ہو۔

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

## کلیدی جدول

کسی ویجٹ کا `keys` کلیدی تفصیلات (key specs) کو کمانڈز سے جوڑتا ہے۔ جب کوئی کلید فوکس کے راستے پر کسی ویجٹ تک پہنچتی ہے تو اس کے `on_key` سے پہلے اس کا جدول دیکھا جاتا ہے۔ جدول کلاس درجہ بندی میں نیچے کی طرف ضم ہوتے ہیں، اور سب کلاس کی بندش غالب رہتی ہے۔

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

- **کلیدی تفصیلات** چھوٹے حروف میں ہوتی ہیں، موڈیفائر اس ترتیب میں: `ctrl+alt+shift+super`؛ اسپیس `space` ہے اور `+` ہے `plus`۔ کورڈ (chord) خالی جگہ سے الگ کی گئی کلیدیں ہیں: `"ctrl+k b"`۔ جو تفصیل کسی کلید سے میل نہ کھا سکے وہ کلاس بنتے وقت ہی رد کر دی جاتی ہے۔
- **جس کمانڈ کو کوئی نہ سنبھالے وہ غیر فعال ہوتی ہے**، اور غیر فعال کمانڈ کی کلید یوں آگے گزر جاتی ہے جیسے بائنڈ ہی نہ ہو۔
- **فیصلہ قریب ترین ہینڈلر کرتا ہے۔** وجہ بتانے کے لیے [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) کو اوور رائیڈ کریں (مدھم مینو آئٹم یا کلیدی پٹی کا آئٹم اسے ٹول ٹپ کے طور پر دکھاتا ہے)؛ [`enables()`](../../reference/navkit/widget.md#widgetenables) دراصل `not refusal(...)` ہے۔
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) ٹوگل کے لیے `True`/`False` واپس کرتا ہے، جسے مینو ٹک کے نشان کے طور پر دکھاتا ہے؛ باقی ہر چیز کے لیے `None`۔
- یہ قدریں ری ایکٹو حالت سے پڑھیں: مینو اور کلیدی پٹی ہر فریم میں ان سے پوچھتے ہیں۔

مارک اپ میں جدول روٹ پر ایک `keys:` بلاک ہوتا ہے:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## ایپلیکیشن کا جدول

`Application.keys` کسی بھی ویجٹ سے پہلے دیکھا جاتا ہے، ان کلیدوں کے لیے جنہیں ہر جگہ کام کرنا ہے، اور **جب تک کوئی موڈل کھلا ہو یہ ایک طرف ہٹا رہتا ہے**۔ ایپلیکیشن کا اپنا `on_key` کلید کو اس جدول کے بعد اور ویجٹس سے پہلے دیکھتا ہے۔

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

## کوڈ سے کمانڈ چلانا

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) کمانڈ کو یوں مانگتا ہے جیسے اس کی کلید دبائی گئی ہو؛ مینو آئٹم اور کلیدی پٹی کے بٹن اسی کو کال کرتے ہیں۔ [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) اور [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) وہ بتاتے ہیں جو مینو کو دکھانا ہوتا ہے۔

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## کلیدی پٹی

Navigator کی کلیدی پٹی بندشوں سے پڑھی جاتی ہے: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) ہر وہ کلید ہے جو اس جگہ سے جہاں اس وقت کی بورڈ ہے کوئی کمانڈ مانگتی ہے، قریب ترین پہلے۔ [`key_label()`](../../reference/navkit/commands.md#key_label) کلید کو دکھانے کے لیے لکھتا ہے، اور [`key_for()`](../../reference/navkit/commands.md#key_for) وہ کلید ڈھونڈتا ہے جو کوئی کمانڈ چلاتی ہے۔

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

یوں کلیدی پٹی *F3 View* پورا دکھاتی ہے اور *F4 Edit* مدھم۔ جو کلیدیں کوئی ویجٹ جدول کے بغیر لیتا ہے (فہرست کا Space، کسی موڈ کے تیر) وہ [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) کے ذریعے `(label, caption)` جوڑوں کی صورت میں کلیدی پٹی کو پیش کی جاتی ہیں۔ ہر کلیدی اشارہ کلیدی پٹی پر ہی آتا ہے، کبھی ونڈو کے فریم میں نہیں۔
