<!-- source: 720aa5a61f92 -->
# Събития, команди и клавиши

Входът слиза надолу до уиджета, който има фокуса; собствените събития на уиджета се изкачват нагоре от него. Командата е
събитие, което потребителят иска с клавиш, от меню или с бутон, където и да е клавиатурата.

## Събития и техните обработчици

[`Event`](../../reference/navkit/events.md#event) е замразен (frozen) dataclass. Името на обработчика му се извежда от
името на класа: премахнете `Event`, запишете остатъка в snake_case и добавете отпред `on_`.

| Събитие | Обработчик |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ваше) | `on_click` |
| `MakeDirectory` (команда) | `on_make_directory` |

Всеки обработчик е `async def` и връща `True`, когато е обработил събитието.

## Собствени събития

Декларирайте събитието, впишете го в `emits` на уиджета и го изпратете с
[`emit()`](../../reference/navkit/widget.md#widgetemit). Събитието отива първо до самия уиджет, после до всеки негов
предшественик и накрая до приложението, като спира при първия обработчик, който върне `True`.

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

В маркирането събитие на дъщерен уиджет се свързва с метод чрез неговия id: `on_<id>_<event>` (вижте
[Езикът `.nml`](07-nml-syntax.md)).

## Команди

[`Command`](../../reference/navkit/commands.md#command) е събитие с `title` за менютата и реда с клавиши. Изпраща се от
уиджета с фокуса навън, така че **командата се изпълнява от най-близкия уиджет, който има обработчик за нея**, без
значение кой е обвързал клавиша.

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

## Таблици с клавиши

`keys` на уиджета съпоставя описания на клавиши с команди. Когато клавиш стигне до уиджет по пътя на фокуса, неговата
таблица се проверява преди `on_key`. Таблиците се сливат надолу по йерархията на класовете, като обвързването на
подкласа печели.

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

- **Описанията на клавиши** се пишат с малки букви, а модификаторите са в реда `ctrl+alt+shift+super`; интервалът е
  `space`, а `+` е `plus`. Акорд (chord) е поредица от клавиши, разделени с интервал: `"ctrl+k b"`. Описание, което не може
  да съвпадне с никой клавиш, се отхвърля още при създаването на класа.
- **Команда, която никой не обработва, е забранена**, а клавишът на забранена команда продължава нататък, все едно не
  е обвързан.
- **Решава най-близкият обработчик.** Предефинирайте
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), за да кажете защо не (засивен елемент на менюто
  или на реда с клавиши го показва като подсказка);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) е `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) връща `True`/`False` за превключвател, който
  менюто показва с отметка, и `None` за всичко останало.
- Изчислявайте ги от реактивно състояние: менютата и редът с клавиши ги питат на всеки кадър.

В маркирането таблицата е блок `keys:` на корена:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Таблицата на приложението

`Application.keys` се проверява преди всеки уиджет, за клавиши, които трябва да работят навсякъде, и **се отдръпва,
докато е отворен модален прозорец**. Собственият `on_key` на приложението вижда клавиша след тази таблица и преди
уиджетите.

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

## Изпълнение на команда от кода

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) иска команда така, сякаш е
натиснат нейният клавиш; елементите на менюто и бутоните на реда с клавиши го извикват.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) и
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) отговарят на това, което менюто трябва
да покаже.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Редът с клавиши

Редът с клавиши на Navigator се извлича от обвързванията: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
дава всеки клавиш, който иска команда от мястото, където е клавиатурата в момента, като най-близките са първи.
[`key_label()`](../../reference/navkit/commands.md#key_label) изписва клавиш за показване, а
[`key_for()`](../../reference/navkit/commands.md#key_for) намира клавиша, който изпълнява дадена команда.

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

Така редът с клавиши показва *F3 View* изцяло, а *F4 Edit* засивено. Клавишите, които уиджетът приема без таблица
(интервалът в списък, стрелките в даден режим), се предлагат на реда с клавиши чрез
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) като двойки `(label, caption)`. Мястото на всяка
подсказка за клавиш е на реда с клавиши, никога в рамката на прозореца.
