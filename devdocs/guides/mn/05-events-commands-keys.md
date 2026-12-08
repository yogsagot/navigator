<!-- source: 720aa5a61f92 -->
# Үйл явдал, тушаал ба товч

Оролт фокустай виджет хүртэл доош дамждаг; виджетийн өөрийн үйл явдал түүнээс дээш дамждаг. Тушаал гэдэг нь хэрэглэгчийн товч, цэс эсвэл товчлуураар хүссэн үйл явдал бөгөөд гар хаана ч байсан ажиллана.

## Үйл явдал ба тэдгээрийн боловсруулагч

[`Event`](../../reference/navkit/events.md#event) нь өөрчлөгдөхгүй (frozen) dataclass юм. Түүний боловсруулагчийн нэр классын нэрээс гарна: `Event`-ийг хасч, үлдсэнийг snake_case болгож, урд нь `on_` залгана.

| Үйл явдал | Боловсруулагч |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (таных) | `on_click` |
| `MakeDirectory` (тушаал) | `on_make_directory` |

Боловсруулагч бүр `async def` бөгөөд үйл явдлыг шийдсэн бол `True` буцаана.

## Өөрийн үйл явдлыг илгээх

Үйл явдлаа зарлаж, виджетийн `emits`-д жагсааж, [`emit()`](../../reference/navkit/widget.md#widgetemit)-ээр илгээнэ үү. Үйл явдал эхлээд виджет өөрт нь, дараа нь өвөг бүрт, дараа нь програмд очих бөгөөд `True` буцаасан анхны боловсруулагч дээр зогсоно.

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

Тэмдэглэгээ нь хүүхэд виджетийн үйл явдлыг түүний id-аар метод руу холбоно: `on_<id>_<event>` ([`.nml` хэл](07-nml-syntax.md)-ийг үзнэ үү).

## Тушаал

[`Command`](../../reference/navkit/commands.md#command) нь цэс болон товчны мөрд зориулсан `title`-тэй үйл явдал юм. Түүнийг фокустай виджетээс гадагш илгээдэг тул товчийг хэн холбосноос үл хамааран **боловсруулагчтай хамгийн ойрын виджет түүнийг гүйцэтгэнэ**.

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

## Товчны хүснэгт

Виджетийн `keys` нь товчны тодорхойлолтыг тушаалд харгалзуулна. Фокусын зам дээрх виджетэд товч ирэхэд түүний `on_key`-ээс өмнө хүснэгтийг нь хайна. Хүснэгтүүд классын шатлалаар доош нийлэх бөгөөд дэд классын холболт давамгайлна.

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

- **Товчны тодорхойлолт** жижиг үсгээр бичигдэх бөгөөд модификаторууд `ctrl+alt+shift+super` дарааллаар байна; хоосон зай нь `space`, `+` нь `plus`. Хослол (chord) нь зайгаар тусгаарласан товчнууд: `"ctrl+k b"`. Ямар ч товчтой таарч чадахгүй тодорхойлолтыг класс үүсэх үед татгалзана.
- **Хэн ч боловсруулдаггүй тушаал идэвхгүй байна**, мөн идэвхгүй тушаалын товч холбогдоогүй мэт цааш дамжина.
- **Хамгийн ойрын боловсруулагч шийднэ.** Яагаад болохгүйг хэлэхийн тулд [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)-ийг дахин тодорхойлно уу (саарал болсон цэсийн зүйл эсвэл товчны мөрийн зүйл үүнийг зөвлөмж (tooltip) болгон харуулна); [`enables()`](../../reference/navkit/widget.md#widgetenables) нь `not refusal(...)` юм.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) нь сэлгэгчийн хувьд `True`/`False` буцаах бөгөөд цэс үүнийг тэмдэглэгээгээр харуулна; бусад бүх зүйлд `None`.
- Эдгээрийг реактив төлвөөс уншина уу: цэс болон товчны мөр кадр бүрт тэднээс асууна.

Тэмдэглэгээнд хүснэгт нь root дээрх `keys:` блок байна:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Програмын хүснэгт

`Application.keys`-ийг аливаа виджетээс өмнө, хаана ч ажиллах ёстой товчнуудад зориулан шалгадаг бөгөөд **модал цонх нээлттэй үед зайлсхийнэ**. Програмын өөрийн `on_key` нь товчийг энэ хүснэгтийн дараа, виджетүүдээс өмнө харна.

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

## Тушаалыг кодоос гүйцэтгэх

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) нь тушаалыг түүний товч дарагдсан мэт хүснэ; цэсийн зүйлс болон товчны мөрийн товчлуурууд үүнийг дууддаг. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) болон [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) нь цэсэд харуулах шаардлагатай зүйлд хариулна.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Товчны мөр

Navigator-ийн товчны мөрийг холболтуудаас уншдаг: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) нь гар одоо байгаа газраас тушаал хүсдэг бүх товч бөгөөд хамгийн ойрынх нь эхэнд. [`key_label()`](../../reference/navkit/commands.md#key_label) нь товчийг харуулахаар бичдэг, [`key_for()`](../../reference/navkit/commands.md#key_for) нь тушаалыг гүйцэтгэдэг товчийг олдог.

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

Иймээс товчны мөр *F3 View* зүйлийг бүтнээр, *F4 Edit* зүйлийг саарлаар харуулна. Виджетийн хүснэгтгүйгээр авдаг товчнуудыг (жагсаалтын Space, горимын сумнууд) [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) нь `(label, caption)` хосууд хэлбэрээр товчны мөрд санал болгоно. Товчны зөвлөмж бүр товчны мөрд байх ёстой, цонхны хүрээнд хэзээ ч биш.
