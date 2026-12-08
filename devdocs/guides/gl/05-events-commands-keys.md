<!-- source: 720aa5a61f92 -->
# Eventos, ordes e teclas

A entrada baixa ata o widget que ten o foco; os eventos propios dun widget soben desde el. Unha orde é un evento que o
usuario pide, cunha tecla, un menú ou un botón, alí onde estea o teclado.

## Os eventos e os seus manexadores

Un [`Event`](../../reference/navkit/events.md#event) é unha dataclass conxelada. O nome do seu manexador derívase do
nome da clase: quítase `Event`, o resto pásase a snake_case e engádeselle o prefixo `on_`.

| Evento | Manexador |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (seu) | `on_click` |
| `MakeDirectory` (unha orde) | `on_make_directory` |

Todo manexador é `async def` e devolve `True` cando se ocupou do evento.

## Emitir os seus propios eventos

Declare o evento, inclúao na lista `emits` do widget e emítao con
[`emit()`](../../reference/navkit/widget.md#widgetemit). O evento vai ao propio widget, despois a cada antecesor e
despois á aplicación, e detense no primeiro manexador que devolve `True`.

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

O marcado conecta o evento dun fillo a un método polo seu id: `on_<id>_<event>` (vexa
[A linguaxe `.nml`](07-nml-syntax.md)).

## Ordes

Unha [`Command`](../../reference/navkit/commands.md#command) é un evento cun `title` para os menús e a barra de
teclas. Emítese desde o widget que ten o foco cara a fóra, así que **execútaa o widget máis próximo que teña o
manexador**, sexa quen sexa quen vinculou a tecla.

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

## Táboas de teclas

O `keys` dun widget asocia especificacións de teclas con ordes. Cando unha tecla chega a un widget do camiño do foco,
búscase na súa táboa antes de chamar ao seu `on_key`. As táboas combínanse ao longo da xerarquía de clases, e gaña a
vinculación da subclase.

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

- **As especificacións de teclas** van en minúsculas, cos modificadores na orde `ctrl+alt+shift+super`; o espazo é
  `space` e `+` é `plus`. Un acorde son teclas separadas por un espazo: `"ctrl+k b"`. Unha especificación que non pode
  corresponder a ningunha tecla rexéitase cando se crea a clase.
- **Unha orde que ninguén manexa está desactivada**, e a tecla dunha orde desactivada pasa de largo coma se non
  estivese vinculada.
- **Decide o manexador máis próximo.** Sobrescriba
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) para dicir por que non (unha entrada do menú
  ou da barra de teclas en gris amósao como información emerxente);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) é `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) devolve `True`/`False` para un interruptor, que
  un menú amosa cunha marca de verificación; `None` para calquera outra cousa.
- Lea estes valores do estado reactivo: os menús e a barra de teclas pregúntanos en cada fotograma.

No marcado a táboa é un bloque `keys:` na raíz:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## A táboa da aplicación

`Application.keys` consúltase antes que calquera widget, para as teclas que deben funcionar en todas partes, e **ponse
á parte mentres hai un modal aberto**. O propio `on_key` da aplicación ve a tecla despois desa táboa e antes que os
widgets.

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

## Executar unha orde desde o código

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) pide unha orde coma se se
premese a súa tecla; chámana as entradas dos menús e os botóns da barra de teclas.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) e
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) responden o que un menú precisa
amosar.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## A barra de teclas

A barra de teclas de Navigator lese das vinculacións: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
é cada tecla que pide unha orde desde onde está agora o teclado, a máis próxima primeiro.
[`key_label()`](../../reference/navkit/commands.md#key_label) escribe unha tecla para amosala, e
[`key_for()`](../../reference/navkit/commands.md#key_for) atopa a tecla que executa unha orde.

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

Así, unha barra de teclas amosa *F3 View* enteiro e *F4 Edit* en gris. As teclas que un widget atende sen táboa (o
Space dunha lista, as frechas dun modo) ofrécense á barra de teclas mediante
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) como parellas `(label, caption)`. Toda indicación de
tecla pertence á barra de teclas, nunca ao marco dunha xanela.
