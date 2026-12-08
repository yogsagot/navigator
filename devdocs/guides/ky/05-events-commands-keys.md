<!-- source: 720aa5a61f92 -->
# Окуялар, буйруктар жана баскычтар

Киргизүү фокустагы виджетке чейин ылдый түшөт; виджеттин өз окуялары андан жогору көтөрүлөт. Буйрук -- колдонуучу
клавиатурадагы баскыч, меню же диалогдогу баскыч аркылуу сураган окуя, клавиатура кайда болбосун.

## Окуялар жана алардын иштеткичтери

[`Event`](../../reference/navkit/events.md#event) -- өзгөрүлбөс (frozen) dataclass. Анын иштеткичинин аты класстын
атынан чыгарылат: `Event` сөзүн алып салып, калганын snake_case түрүнө келтирип, алдына `on_` кошуңуз.

| Окуя | Иштеткич |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (сиздики) | `on_click` |
| `MakeDirectory` (буйрук) | `on_make_directory` |

Ар бир иштеткич `async def` болот жана окуяны иштеткенде `True` кайтарат.

## Өз окуяңызды жиберүү

Окуяны жарыялаңыз, аны виджеттин `emits` тизмесине кошуңуз жана
[`emit()`](../../reference/navkit/widget.md#widgetemit) аркылуу жибериңиз. Окуя адегенде виджеттин өзүнө, анан ар бир
ата-тегине, андан кийин тиркемеге барат жана `True` кайтарган биринчи иштеткичте токтойт.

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

Белгилөө баланын окуясын методго анын id аркылуу туташтырат: `on_<id>_<event>` ([`.nml` тили](07-nml-syntax.md)
барагын караңыз).

## Буйруктар

[`Command`](../../reference/navkit/commands.md#command) -- меню жана баскыч тилкеси үчүн `title` касиети бар окуя. Ал
фокустагы виджеттен сыртка карай жиберилет, ошондуктан баскычты ким байлаганына карабастан **аны иштеткичи бар эң
жакын виджет аткарат**.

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

## Баскычтар таблицалары

Виджеттин `keys` касиети баскыч белгилерин буйруктарга дал келтирет. Баскыч фокус жолундагы виджетке жеткенде, анын
`on_key` методунан мурун таблицасы каралат. Таблицалар класстардын иерархиясы боюнча ылдый биригет, туунду класстын
байлоосу утат.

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

- **Баскыч белгилери** кичине тамгалар менен жазылат, модификаторлор `ctrl+alt+shift+super` тартибинде; боштук --
  `space`, `+` -- `plus`. Аккорд -- боштук менен бөлүнгөн баскычтар: `"ctrl+k b"`. Эч бир баскычка дал келе албаган
  белги класс түзүлгөндө четке кагылат.
- **Аны эч ким иштетпеген буйрук өчүрүлгөн болот**, ал эми өчүрүлгөн буйруктун баскычы байланбагандай андан ары
  өтүп кетет.
- **Эң жакын иштеткич чечет.** Себебин айтуу үчүн
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) методун кайра аныктаңыз (боз меню пункту же
  баскыч тилкесинин пункту аны калкып чыгуучу кеңеш катары көрсөтөт);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) -- бул `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) которгуч үчүн `True`/`False` кайтарат, аны меню
  белгиче менен көрсөтөт; калган баары үчүн `None`.
- Буларды реактивдүү абалдан окуңуз: меню жана баскыч тилкеси аларды ар бир кадрда сурашат.

Белгилөөдө таблица -- тамырдагы `keys:` блогу:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Тиркеменин таблицасы

`Application.keys` ар кандай виджеттен мурун каралат, бардык жерде иштеши керек болгон баскычтар үчүн, жана **модалдык
терезе ачык турганда четте турат**. Тиркеменин өз `on_key` методу баскычты ошол таблицадан кийин жана виджеттерден
мурун көрөт.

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

## Буйрукту коддон аткаруу

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) буйрукту анын баскычы
басылгандай сурайт; меню пункттары жана баскыч тилкесинин баскычтары аны чакырат.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) жана
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) меню эмнени көрсөтүшү керек экенине
жооп берет.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Баскыч тилкеси

Navigator'дун баскыч тилкеси байлоолордон окулат:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) -- клавиатура азыр турган жерден буйрук сураган бардык баскычтар, эң жакындары биринчи.
[`key_label()`](../../reference/navkit/commands.md#key_label) баскычты көрсөтүү үчүн жазат, ал эми
[`key_for()`](../../reference/navkit/commands.md#key_for) буйрукту аткарган баскычты табат.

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

Ошентип баскыч тилкеси *F3 View* пунктун толук, ал эми *F4 Edit* пунктун боз көрсөтөт. Виджет таблицасыз кабыл алган
баскычтарды (тизмедеги Space, кайсы бир режимдеги жебелер)
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) баскыч тилкесине `(label, caption)` жуптары катары
сунуштайт. Ар бир баскыч кеңеши баскыч тилкесинде болушу керек, эч качан терезенин алкагында эмес.
