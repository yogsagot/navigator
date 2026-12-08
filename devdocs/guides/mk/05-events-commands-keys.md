<!-- source: 720aa5a61f92 -->
# Настани, команди и тастери

Влезот патува надолу до виџетот што е во фокус; сопствените настани на виџетот патуваат нагоре од него. Командата е
настан што корисникот го бара, со тастер, мени или копче, каде и да е тастатурата.

## Настаните и нивните ракувачи

[`Event`](../../reference/navkit/events.md#event) е замрзната (frozen) dataclass. Името на неговиот ракувач се изведува
од името на класата: се отстранува `Event`, остатокот се пишува во snake_case и пред него се додава `on_`.

| Настан | Ракувач |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ваш) | `on_click` |
| `MakeDirectory` (команда) | `on_make_directory` |

Секој ракувач е `async def` и враќа `True` кога го обработил настанот.

## Емитување сопствени настани

Декларирајте го настанот, наведете го во `emits` на виџетот и емитувајте го со
[`emit()`](../../reference/navkit/widget.md#widgetemit). Настанот оди до самиот виџет, потоа до секој негов предок,
потоа до апликацијата, и застанува кај првиот ракувач што ќе врати `True`.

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

Јазикот за означување го поврзува настанот на дете со метод преку неговиот id: `on_<id>_<event>` (видете
[Јазикот `.nml`](07-nml-syntax.md)).

## Команди

[`Command`](../../reference/navkit/commands.md#command) е настан со `title` за менијата и лентата со тастери. Се
емитува од виџетот во фокус нанадвор, така што **ја извршува најблискиот виџет што има ракувач**, кој и да го врзал
тастерот.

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

## Табели на тастери

`keys` на виџетот ги пресликува спецификациите на тастери во команди. Кога тастер ќе стигне до виџет на патеката на
фокусот, неговата табела се пребарува пред неговиот `on_key`. Табелите се спојуваат надолу по хиерархијата на класи, а
врзувањето на подкласата победува.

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

- **Спецификациите на тастери** се со мали букви, модификаторите по редоследот `ctrl+alt+shift+super`; празното место
  е `space`, `+` е `plus`. Акорд (chord) се тастери одделени со празно место: `"ctrl+k b"`. Спецификација што не може
  да одговара на ниеден тастер се одбива уште кога се создава класата.
- **Команда што никој не ја обработува е оневозможена**, а тастерот на оневозможена команда пропаѓа понатаму како да
  не е врзан.
- **Одлучува најблискиот ракувач.** Препокријте го
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) за да кажете зошто не (засивената ставка од
  менито или од лентата со тастери го прикажува тоа како совет (tooltip));
  [`enables()`](../../reference/navkit/widget.md#widgetenables) е `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) враќа `True`/`False` за прекинувач, што менито
  го прикажува како штиклирање; `None` за сè друго.
- Читајте ги од реактивната состојба: менијата и лентата со тастери ги прашуваат во секој кадар.

Во јазикот за означување табелата е блок `keys:` на коренот:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Табелата на апликацијата

`Application.keys` се консултира пред кој било виџет, за тастери што мора да работат насекаде, и **се тргнува
настрана додека е отворен модален прозорец**. Сопствениот `on_key` на апликацијата го гледа тастерот по таа табела, а
пред виџетите.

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

## Извршување команда од код

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) бара команда како да бил
притиснат нејзиниот тастер; ставките од менито и копчињата на лентата со тастери ја повикуваат.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) и
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) одговараат на она што менито треба да
го прикаже.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Лентата со тастери

Лентата со тастери на Navigator се чита од врзувањата: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
е секој тастер што бара команда од местото каде што е тастатурата сега, најблиските прво.
[`key_label()`](../../reference/navkit/commands.md#key_label) го испишува тастерот за прикажување, а
[`key_for()`](../../reference/navkit/commands.md#key_for) го наоѓа тастерот што извршува дадена команда.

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

Значи лентата со тастери го прикажува *F3 View* целосно, а *F4 Edit* засивено. Тастерите што виџетот ги прима без
табела (Space во листа, стрелките во некој режим) ги нуди на лентата со тастери
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) како парови `(label, caption)`. Секој совет за тастер
припаѓа на лентата со тастери, никогаш во рамката на прозорецот.
