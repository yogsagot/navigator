<!-- source: 720aa5a61f92 -->
# События, команды и клавиши

Ввод спускается к виджету, у которого фокус; собственные события виджета поднимаются от него вверх. Команда — это
событие, которое пользователь запрашивает клавишей, через меню или кнопкой, где бы ни находилась клавиатура.

## События и их обработчики

[`Event`](../../reference/navkit/events.md#event) — неизменяемый (frozen) dataclass. Имя его обработчика выводится из
имени класса: отбросьте `Event`, переведите остаток в snake_case и добавьте спереди `on_`.

| Событие | Обработчик |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (ваше) | `on_click` |
| `MakeDirectory` (команда) | `on_make_directory` |

Каждый обработчик — `async def` и возвращает `True`, если он обработал событие.

## Собственные события

Объявите событие, перечислите его в `emits` виджета и отправьте его через
[`emit()`](../../reference/navkit/widget.md#widgetemit). Событие попадает к самому виджету, затем к каждому его предку,
затем к приложению и останавливается на первом обработчике, который вернул `True`.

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

Разметка связывает событие дочернего виджета с методом по его id: `on_<id>_<event>` (см.
[Язык `.nml`](07-nml-syntax.md)).

## Команды

[`Command`](../../reference/navkit/commands.md#command) — это событие с `title` для меню и строки клавиш. Оно
отправляется от виджета с фокусом наружу, поэтому **команду выполняет ближайший виджет с обработчиком**, кто бы ни
назначил клавишу.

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

## Таблицы клавиш

`keys` виджета сопоставляет описания клавиш с командами. Когда клавиша доходит до виджета на пути фокуса, его таблица
просматривается раньше его `on_key`. Таблицы объединяются вниз по иерархии классов, и назначение подкласса побеждает.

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

- **Описания клавиш** пишутся строчными буквами, модификаторы — в порядке `ctrl+alt+shift+super`; пробел — это
  `space`, `+` — это `plus`. Аккорд — клавиши через пробел: `"ctrl+k b"`. Описание, которое не может совпасть ни с
  одной клавишей, отвергается при создании класса.
- **Команда, которую никто не обрабатывает, отключена**, и клавиша отключённой команды проходит дальше, как будто она
  не назначена.
- **Решает ближайший обработчик.** Переопределите
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal), чтобы сказать, почему нет (серый пункт меню
  или строки клавиш показывает это во всплывающей подсказке);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) — это `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) возвращает `True`/`False` для переключателя,
  который меню показывает галочкой, и `None` для всего остального.
- Вычисляйте их из реактивного состояния: меню и строка клавиш спрашивают их в каждом кадре.

В разметке таблица — это блок `keys:` в корне:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Таблица приложения

`Application.keys` просматривается раньше любого виджета, для клавиш, которые должны работать везде, и **отходит в
сторону, пока открыт модальный диалог**. Собственный `on_key` приложения видит клавишу после этой таблицы и до
виджетов.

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

## Выполнение команды из кода

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) запрашивает команду так,
как будто была нажата её клавиша; его вызывают пункты меню и кнопки строки клавиш.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) и
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) отвечают на то, что нужно показать
меню.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Строка клавиш

Строка клавиш Navigator строится по назначениям: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
— это все клавиши, запрашивающие команду из того места, где сейчас клавиатура, начиная с ближайших.
[`key_label()`](../../reference/navkit/commands.md#key_label) записывает клавишу для показа, а
[`key_for()`](../../reference/navkit/commands.md#key_for) находит клавишу, которая выполняет команду.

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

Так строка клавиш показывает *F3 View* полностью, а *F4 Edit* серым. Клавиши, которые виджет принимает без таблицы
(Space в списке, стрелки в каком-либо режиме), предлагаются строке клавиш через
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) парами `(label, caption)`. Место каждой подсказки
клавиши — на строке клавиш, а не в рамке окна.
