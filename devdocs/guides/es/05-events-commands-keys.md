<!-- source: 720aa5a61f92 -->
# Eventos, comandos y teclas

La entrada baja hasta el widget que tiene el foco; los eventos propios de un widget suben desde él. Un comando es un
evento que pide el usuario, con una tecla, un menú o un botón, esté donde esté el teclado.

## Los eventos y sus manejadores

Un [`Event`](../../reference/navkit/events.md#event) es una dataclass congelada. El nombre de su manejador se deriva
del nombre de la clase: se quita `Event`, el resto se pasa a snake_case y se le antepone `on_`.

| Evento | Manejador |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (uno propio) | `on_click` |
| `MakeDirectory` (un comando) | `on_make_directory` |

Todo manejador es `async def` y devuelve `True` cuando se ha ocupado del evento.

## Emitir eventos propios

Declare el evento, añádalo a `emits` del widget y llame a [`emit()`](../../reference/navkit/widget.md#widgetemit)
con él. El evento va al propio widget, luego a cada antecesor y luego a la aplicación, y se detiene en el primer
manejador que devuelve `True`.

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

El marcado conecta el evento de un hijo con un método por su id: `on_<id>_<event>` (véase
[El lenguaje `.nml`](07-nml-syntax.md)).

## Comandos

Un [`Command`](../../reference/navkit/commands.md#command) es un evento con un `title` para los menús y la barra de
teclas. Se emite desde el widget con el foco hacia fuera, así que **lo ejecuta el widget más cercano que tenga el
manejador**, sea quien sea quien asignó la tecla.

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

## Tablas de teclas

El atributo `keys` de un widget asocia especificaciones de teclas con comandos. Cuando una tecla llega a un widget
de la ruta del foco, se busca en su tabla antes que en su `on_key`. Las tablas se combinan a lo largo de la jerarquía
de clases, y gana la asignación de la subclase.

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

- **Las especificaciones de teclas** van en minúsculas, con los modificadores en el orden `ctrl+alt+shift+super`; un
  espacio es `space` y `+` es `plus`. Un acorde son teclas separadas por un espacio: `"ctrl+k b"`. Una especificación
  que no puede coincidir con ninguna tecla se rechaza al crear la clase.
- **Un comando que nadie maneja está desactivado**, y la tecla de un comando desactivado pasa de largo como si no
  estuviera asignada.
- **Decide el manejador más cercano.** Redefina
  [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) para decir por qué no (un elemento de menú o
  de la barra de teclas en gris lo muestra como información emergente);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) es `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) devuelve `True`/`False` para un conmutador, que
  un menú muestra con una marca; `None` para todo lo demás.
- Calcúlelos a partir del estado reactivo: los menús y la barra de teclas los consultan en cada fotograma.

En el marcado, la tabla es un bloque `keys:` en la raíz:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## La tabla de la aplicación

`Application.keys` se consulta antes que cualquier widget, para las teclas que deben funcionar en todas partes, y
**se hace a un lado mientras hay un modal abierto**. El propio `on_key` de la aplicación ve una tecla después de esa
tabla y antes que los widgets.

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

## Ejecutar un comando desde el código

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) pide un comando como si
se hubiera pulsado su tecla; los elementos de menú y los botones de la barra de teclas lo llaman.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) y
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) responden lo que un menú necesita
mostrar.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## La barra de teclas

La barra de teclas de Navigator se lee de las asignaciones:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) son todas las teclas que piden un comando desde
donde está ahora el teclado, la más cercana primero. [`key_label()`](../../reference/navkit/commands.md#key_label)
escribe una tecla para mostrarla, y [`key_for()`](../../reference/navkit/commands.md#key_for) encuentra la tecla que
ejecuta un comando.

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

Así, una barra de teclas muestra *F3 View* completo y *F4 Edit* en gris. Las teclas que un widget acepta sin tabla
(el Espacio de una lista, las flechas de un modo) se ofrecen a la barra de teclas mediante
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) como pares `(label, caption)`. Toda indicación de
tecla va en la barra de teclas, nunca en el marco de una ventana.
