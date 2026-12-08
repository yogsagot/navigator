<!-- source: 720aa5a61f92 -->
# Eventos, comandos e teclas

A entrada desce até o widget que tem o foco; os eventos do próprio widget sobem a partir dele. Um comando é um evento
que o usuário pede, por tecla, menu ou botão, onde quer que o teclado esteja.

## Eventos e seus tratadores

Um [`Event`](../../reference/navkit/events.md#event) é um dataclass congelado (frozen). O nome do seu tratador é
derivado do nome da classe: tire `Event`, converta o resto para snake_case e acrescente `on_` na frente.

| Evento | Tratador |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (seu) | `on_click` |
| `MakeDirectory` (um comando) | `on_make_directory` |

Todo tratador é `async def` e retorna `True` quando tratou o evento.

## Emitindo os seus próprios

Declare o evento, liste-o em `emits` do widget e chame [`emit()`](../../reference/navkit/widget.md#widgetemit) com ele.
O evento vai para o próprio widget, depois para cada ancestral, depois para a aplicação, e para no primeiro tratador
que retornar `True`.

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

A marcação liga o evento de um filho a um método pelo seu id: `on_<id>_<event>` (veja
[A linguagem `.nml`](07-nml-syntax.md)).

## Comandos

Um [`Command`](../../reference/navkit/commands.md#command) é um evento com um `title` para os menus e a barra de
teclas. Ele é emitido do widget com foco para fora, então **o widget mais próximo que tem o tratador o executa**,
seja quem for que vinculou a tecla.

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

## Tabelas de teclas

O `keys` de um widget mapeia especificações de tecla para comandos. Quando uma tecla chega a um widget no caminho do
foco, a sua tabela é consultada antes do seu `on_key`. As tabelas se combinam ao longo da hierarquia de classes, e o
vínculo da subclasse vence.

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

- **Especificações de tecla** são em minúsculas, com os modificadores na ordem `ctrl+alt+shift+super`; o espaço é
  `space`, e `+` é `plus`. Um acorde são teclas separadas por um espaço: `"ctrl+k b"`. Uma especificação que não
  pode corresponder a nenhuma tecla é recusada quando a classe é criada.
- **Um comando que ninguém trata fica desabilitado**, e a tecla de um comando desabilitado passa adiante como se não
  estivesse vinculada.
- **O tratador mais próximo decide.** Sobrescreva
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) para dizer por que não (um item de menu ou da
  barra de teclas acinzentado o mostra como dica); [`enables()`](../../reference/navkit/widget.md#widgetenables) é
  `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) retorna `True`/`False` para uma alternância, que
  um menu mostra como uma marca de seleção; `None` para qualquer outra coisa.
- Leia esses valores de estado reativo: os menus e a barra de teclas os consultam a cada quadro.

Na marcação, a tabela é um bloco `keys:` na raiz:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## A tabela da aplicação

`Application.keys` é consultada antes de qualquer widget, para as teclas que precisam funcionar em toda parte, e
**fica de lado enquanto há um modal aberto**. O próprio `on_key` da aplicação vê uma tecla depois dessa tabela e
antes dos widgets.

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

## Executando um comando a partir do código

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) pede um comando como se a
sua tecla tivesse sido pressionada; os itens de menu e os botões da barra de teclas o chamam.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) e
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) respondem o que um menu precisa mostrar.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## A barra de teclas

A barra de teclas do Navigator é lida dos vínculos: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings)
são todas as teclas que pedem um comando a partir de onde o teclado está agora, da mais próxima para a mais distante.
[`key_label()`](../../reference/navkit/commands.md#key_label) escreve uma tecla para exibição, e
[`key_for()`](../../reference/navkit/commands.md#key_for) encontra a tecla que executa um comando.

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

Assim, uma barra de teclas mostra *F3 View* normalmente e *F4 Edit* acinzentado. As teclas que um widget recebe sem
tabela (o Space de uma lista, as setas de um modo) são oferecidas à barra de teclas por
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) como pares `(label, caption)`. Toda dica de tecla
pertence à barra de teclas, nunca à moldura de uma janela.
