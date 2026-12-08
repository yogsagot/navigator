<!-- source: 720aa5a61f92 -->
# Ҳодисаҳо, фармонҳо ва тугмаҳо

Воридот ба поён, то виҷети фокусдор мефарояд; ҳодисаҳои худи виҷет аз он ба боло мебароянд. Фармон ҳодисаест, ки
корбар онро бо тугма, меню ё тугмаи равзана дархост мекунад, новобаста аз он ки клавиатура дар куҷост.

## Ҳодисаҳо ва коркардкунандагони онҳо

[`Event`](../../reference/navkit/events.md#event) dataclass-и тағйирнопазир (frozen) аст. Номи коркардкунандаи он аз
номи синф бароварда мешавад: `Event`-ро партоед, боқимондаро ба snake_case гардонед ва дар пеш `on_` гузоред.

| Ҳодиса | Коркардкунанда |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (аз они шумо) | `on_click` |
| `MakeDirectory` (фармон) | `on_make_directory` |

Ҳар коркардкунанда `async def` аст ва вақте ки ҳодисаро коркард кардааст, `True` бармегардонад.

## Ҳодисаҳои худатон

Ҳодисаро эълон кунед, онро дар `emits`-и виҷет номбар кунед ва бо [`emit()`](../../reference/navkit/widget.md#widgetemit)
фиристед. Ҳодиса аввал ба худи виҷет, баъд ба ҳар як аҷдоди он, баъд ба барнома меравад ва дар аввалин
коркардкунандае, ки `True` баргардонад, қатъ мешавад.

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

Нишонагузорӣ ҳодисаи виҷети фарзандро бо `id`-и он ба метод мепайвандад: `on_<id>_<event>` (нигаред ба
[Забони `.nml`](07-nml-syntax.md)).

## Фармонҳо

[`Command`](../../reference/navkit/commands.md#command) ҳодисаест бо `title` барои менюҳо ва лавҳаи тугмаҳо. Он аз
виҷети фокусдор ба берун фиристода мешавад, бинобар ин **онро наздиктарин виҷете иҷро мекунад, ки коркардкунанда
дорад**, новобаста аз он ки тугмаро кӣ пайвастааст.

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

## Ҷадвалҳои тугмаҳо

`keys`-и виҷет тавсифи тугмаҳоро ба фармонҳо мувофиқ мекунад. Вақте ки тугма ба виҷете дар роҳи фокус мерасад, ҷадвали
он пеш аз `on_key`-и он ҷустуҷӯ мешавад. Ҷадвалҳо дар зинанизоми синфҳо ба поён якҷоя мешаванд ва пайвасти зерсинф
ғолиб меояд.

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

- **Тавсифи тугмаҳо** бо ҳарфҳои хурд навишта мешаванд, тугмаҳои тағйирдиҳанда бо тартиби `ctrl+alt+shift+super`;
  фосила `space` аст, `+` бошад `plus`. Аккорд тугмаҳоест, ки бо фосила ҷудо шудаанд: `"ctrl+k b"`. Тавсифе, ки ба
  ягон тугма мувофиқ омада наметавонад, ҳангоми сохтани синф рад карда мешавад.
- **Фармоне, ки онро ҳеҷ кас коркард намекунад, ғайрифаъол аст**, ва тугмаи фармони ғайрифаъол чунон мегузарад, ки
  гӯё пайваст нашудааст.
- **Наздиктарин коркардкунанда ҳал мекунад.** Барои гуфтани сабаби рад
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)-ро аз нав муайян кунед (банди хокистарии меню ё
  лавҳаи тугмаҳо онро ҳамчун маслиҳат нишон медиҳад); [`enables()`](../../reference/navkit/widget.md#widgetenables)
  ҳамон `not refusal(...)` аст.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) барои фармони гузаранда `True`/`False`
  бармегардонад, ки меню онро ҳамчун аломати қайд нишон медиҳад; барои ҳар чизи дигар `None`.
- Инҳоро аз ҳолати реактивӣ хонед: менюҳо ва лавҳаи тугмаҳо онҳоро дар ҳар кадр мепурсанд.

Дар нишонагузорӣ ҷадвал блоки `keys:` дар решаи ҳуҷҷат аст:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Ҷадвали барнома

`Application.keys` пеш аз ҳар виҷет, барои тугмаҳое, ки бояд дар ҳама ҷо кор кунанд, санҷида мешавад ва **ҳангоми
кушода будани равзанаи модалӣ канор меистад**. `on_key`-и худи барнома тугмаро баъд аз он ҷадвал ва пеш аз виҷетҳо
мебинад.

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

## Иҷрои фармон аз код

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) фармонро чунон дархост
мекунад, ки гӯё тугмаи он пахш шуда бошад; бандҳои меню ва тугмаҳои лавҳаи тугмаҳо онро даъват мекунанд.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) ва
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) ба он чизе ҷавоб медиҳанд, ки меню бояд
нишон диҳад.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Лавҳаи тугмаҳо

Лавҳаи тугмаҳои Navigator аз пайвастҳо хонда мешавад:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) ҳар тугмаест, ки аз ҷои ҳозираи клавиатура
фармон дархост мекунад, аввал наздиктаринҳо. [`key_label()`](../../reference/navkit/commands.md#key_label) тугмаро
барои нишон додан менависад ва [`key_for()`](../../reference/navkit/commands.md#key_for) тугмаеро меёбад, ки фармонро
иҷро мекунад.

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

Ҳамин тавр лавҳаи тугмаҳо *F3 View*-ро пурра ва *F4 Edit*-ро хокистарӣ нишон медиҳад. Тугмаҳоеро, ки виҷет бе ҷадвал
мегирад (Space-и рӯйхат, тирчаҳои ягон ҳолат), [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) ба
лавҳаи тугмаҳо ҳамчун ҷуфтҳои `(label, caption)` пешниҳод мекунад. Ҳар маслиҳати тугма ҷояш дар лавҳаи тугмаҳост, на
ҳеҷ гоҳ дар чаҳорчӯбаи тиреза.
