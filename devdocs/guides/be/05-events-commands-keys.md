<!-- source: 720aa5a61f92 -->
# Падзеі, каманды і клавішы

Увод спускаецца да віджэта, у якога фокус; уласныя падзеі віджэта падымаюцца ад яго ўверх. Каманда — гэта падзея,
якую карыстальнік запытвае клавішай, праз меню або кнопкай, дзе б ні знаходзілася клавіятура.

## Падзеі і іх апрацоўшчыкі

[`Event`](../../reference/navkit/events.md#event) — нязменны (frozen) dataclass. Імя яго апрацоўшчыка выводзіцца з
імя класа: адкіньце `Event`, перавядзіце астатняе ў snake_case і дадайце спераду `on_`.

| Падзея | Апрацоўшчык |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ваша) | `on_click` |
| `MakeDirectory` (каманда) | `on_make_directory` |

Кожны апрацоўшчык — `async def` і вяртае `True`, калі ён апрацаваў падзею.

## Уласныя падзеі

Абвясціце падзею, пералічыце яе ў `emits` віджэта і адпраўце яе праз
[`emit()`](../../reference/navkit/widget.md#widgetemit). Падзея трапляе да самога віджэта, потым да кожнага яго
продка, потым да праграмы і спыняецца на першым апрацоўшчыку, які вярнуў `True`.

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

Разметка звязвае падзею даччынага віджэта з метадам па яго id: `on_<id>_<event>` (гл. [Мова `.nml`](07-nml-syntax.md)).

## Каманды

[`Command`](../../reference/navkit/commands.md#command) — гэта падзея з `title` для меню і радка клавіш. Яна
адпраўляецца ад віджэта з фокусам вонкі, таму **яе выконвае бліжэйшы віджэт з апрацоўшчыкам**, хто б ні прывязаў
клавішу.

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

## Табліцы клавіш

`keys` віджэта супастаўляе апісанні клавіш з камандамі. Калі клавіша даходзіць да віджэта на шляху фокусу, яго
табліца праглядаецца раней за яго `on_key`. Табліцы аб'ядноўваюцца ўніз па іерархіі класаў, і прывязка падкласа
перамагае.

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

- **Апісанні клавіш** пішуцца малымі літарамі, мадыфікатары ў парадку `ctrl+alt+shift+super`; прабел — гэта `space`,
  `+` — гэта `plus`. Акорд — клавішы, падзеленыя прабелам: `"ctrl+k b"`. Апісанне, якое не можа адпавядаць ніводнай
  клавішы, адхіляецца пры стварэнні класа.
- **Каманда, якую ніхто не апрацоўвае, адключаная**, і клавіша адключанай каманды праходзіць далей, як быццам яна не
  прывязаная.
- **Вырашае бліжэйшы апрацоўшчык.** Перавызначце
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), каб сказаць, чаму не (шэры пункт меню або
  радка клавіш паказвае гэта як падказку); [`enables()`](../../reference/navkit/widget.md#widgetenables) — гэта
  `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) вяртае `True`/`False` для каманды, якая ўключаецца і выключаецца, што
  меню паказвае як птушку, і `None` для ўсяго астатняга.
- Чытайце іх з рэактыўнага стану: меню і радок клавіш пытаюцца пра іх кожны кадр.

У разметцы табліца — гэта блок `keys:` у корані:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Табліца праграмы

`Application.keys` праглядаецца раней за любы віджэт, для клавіш, якія павінны працаваць паўсюль, і **адступае ўбок,
пакуль адкрыта мадальнае акно**. Уласны `on_key` праграмы бачыць клавішу пасля гэтай табліцы і перад віджэтамі.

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

## Запуск каманды з кода

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) запытвае каманду так, як
быццам была націснута яе клавіша; пункты меню і кнопкі радка клавіш выклікаюць менавіта яго.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) і
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) адказваюць на тое, што трэба паказаць
меню.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Радок клавіш

Радок клавіш Navigator счытваецца з прывязак: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) —
гэта ўсе клавішы, якія запытваюць каманду з таго месца, дзе цяпер клавіятура, пачынаючы з бліжэйшых.
[`key_label()`](../../reference/navkit/commands.md#key_label) запісвае клавішу для паказу, а
[`key_for()`](../../reference/navkit/commands.md#key_for) знаходзіць клавішу, якая выконвае каманду.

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

Такім чынам, радок клавіш паказвае *F3 View* цалкам, а *F4 Edit* шэрым. Клавішы, якія віджэт прымае без табліцы
(Space у спісе, стрэлкі ў рэжыме), прапануюцца радку клавіш праз
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) як пары `(label, caption)`. Кожная падказка пра
клавішу належыць радку клавіш, ніколі не рамцы акна.
