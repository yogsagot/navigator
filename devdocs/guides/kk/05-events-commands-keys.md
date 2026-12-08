<!-- source: 720aa5a61f92 -->
# Оқиғалар, пәрмендер және пернелер

Енгізу фокустағы виджетке қарай төмен түседі; виджеттің өз оқиғалары одан жоғары көтеріледі. Пәрмен — пайдаланушы
пернемен, мәзір арқылы немесе батырмамен сұрайтын оқиға, пернетақта қай жерде болса да.

## Оқиғалар және олардың өңдеуіштері

[`Event`](../../reference/navkit/events.md#event) — өзгермейтін (frozen) dataclass. Оның өңдеуішінің аты класс атынан
шығарылады: `Event` бөлігін алып тастаңыз, қалғанын snake_case түріне келтіріңіз де, алдына `on_` қосыңыз.

| Оқиға | Өңдеуіш |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (сіздікі) | `on_click` |
| `MakeDirectory` (пәрмен) | `on_make_directory` |

Әр өңдеуіш — `async def`, ол оқиғаны өңдеп болғанда `True` қайтарады.

## Өз оқиғаларыңыз

Оқиғаны жариялаңыз, оны виджеттің `emits` тізіміне енгізіңіз де,
[`emit()`](../../reference/navkit/widget.md#widgetemit) арқылы жіберіңіз. Оқиға алдымен виджеттің өзіне, содан кейін
әрбір ата-бабасына, содан кейін қолданбаға барады және `True` қайтарған бірінші өңдеуіште тоқтайды.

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

Белгілеу тілі еншілес виджеттің оқиғасын әдіске оның id-і бойынша қосады: `on_<id>_<event>` (қараңыз:
[`.nml` тілі](07-nml-syntax.md)).

## Пәрмендер

[`Command`](../../reference/navkit/commands.md#command) — мәзірлер мен перне жолағына арналған `title` бар оқиға. Ол
фокустағы виджеттен сыртқа қарай жіберіледі, сондықтан пернені кім байлағанына қарамастан, **оны өңдеуіші бар ең
жақын виджет орындайды**.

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

## Пернелер кестелері

Виджеттің `keys` атрибуты перне спецификацияларын пәрмендерге сәйкестендіреді. Перне фокус жолындағы виджетке
жеткенде, алдымен оның кестесі қаралады, содан кейін барып `on_key` шақырылады. Кестелер класс иерархиясы бойымен
төмен қарай біріктіріледі, ішкі кластың тағайындауы басым болады.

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

- **Перне спецификациялары** кіші әріппен жазылады, модификаторлар `ctrl+alt+shift+super` ретімен; бос орын —
  `space`, `+` — `plus`. Аккорд (chord) — бос орынмен бөлінген пернелер: `"ctrl+k b"`. Ешбір пернеге сәйкес
  келмейтін спецификация класс жасалған кезде қабылданбайды.
- **Ешкім өңдемейтін пәрмен өшірілген болады**, ал өшірілген пәрменнің пернесі мүлде байланбағандай әрі қарай
  өтеді.
- **Ең жақын өңдеуіш шешеді.** Неге болмайтынын айту үшін
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) әдісін қайта анықтаңыз (сұр түсті мәзір
  тармағы немесе перне жолағының элементі оны қалқымалы кеңес ретінде көрсетеді);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) — бұл `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) ауыстырғыш үшін `True`/`False` қайтарады, оны
  мәзір белгі (tick) ретінде көрсетеді; басқа кез келген пәрмен үшін `None`.
- Бұларды реактивті күйден оқыңыз: мәзірлер мен перне жолағы оларды әр кадр сайын сұрайды.

Белгілеу тілінде кесте түбірдегі `keys:` блогы болып табылады:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Қолданбаның кестесі

`Application.keys` кез келген виджеттен бұрын, барлық жерде жұмыс істеуі тиіс пернелер үшін қаралады және **модаль
терезе ашық тұрғанда шетке шығады**. Қолданбаның өз `on_key` өңдеуіші пернені осы кестеден кейін, бірақ виджеттерден
бұрын көреді.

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

## Пәрменді кодтан орындау

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) пәрменді оның пернесі
басылғандай сұрайды; мәзір тармақтары мен перне жолағының батырмалары оны шақырады.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) және
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) мәзірге не көрсету керегін айтады.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Перне жолағы

Navigator-дың перне жолағы тағайындаулардан оқылады:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) — пернетақта қазір тұрған жерден пәрмен
сұрайтын барлық пернелер, ең жақыны бірінші.
[`key_label()`](../../reference/navkit/commands.md#key_label) пернені көрсету үшін жазып береді, ал
[`key_for()`](../../reference/navkit/commands.md#key_for) пәрменді орындайтын пернені табады.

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

Сонымен перне жолағы *F3 Қарау* тармағын толық, ал *F4 Түзету* тармағын сұр түспен көрсетеді. Виджет кестесіз
қабылдайтын пернелерді (тізімнің Space пернесі, режимнің бағыт пернелері) перне жолағына
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) `(label, caption)` жұптары ретінде ұсынады. Әр
перне кеңесінің орны — перне жолағы, ешқашан терезенің жақтауы емес.
