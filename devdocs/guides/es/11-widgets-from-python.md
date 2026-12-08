<!-- source: 5d5c54aadec6 -->
# Widgets desde Python

Todo lo que hace el marcado se puede hacer en Python: el marcado solo genera Python. En esta página se construyen,
modifican, enlazan, buscan, enfocan y eliminan widgets en código, y se cierran las reglas que muerden.

## Construcción

Todo [`Widget`](../../reference/navkit/widget.md#widget) recibe su geometría y su `parent` como argumentos con nombre.
Un componente recibe además cada propiedad que declara:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Cada hijo que construye el marcado de un componente ya existe después del constructor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Añadir y colocar

`parent.add(child)` (o `parent=` en el constructor) adjunta un widget. Si se añade a un widget que ya está en pantalla,
se dispone y se monta de inmediato.

Un padre `Widget` simple dispone a sus hijos dentro de su propio tamaño, salvo que un lado esté **enlazado**. Para
colocar un hijo uno mismo, enlácelo:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Los hijos de un componente de marcado (un `Dialog`, una `Window`) conservan lo que se les da: un componente nunca
dispone a sus hijos.

## Un widget propio, ejecutado sin pantalla

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Todo manejador `on_*` es `async def`; uno síncrono se rechaza al crear la clase.
- Un manejador devuelve True cuando ha consumido el evento.
- Un atributo reactivo escrito en cualquier sitio repinta todo lo que lo haya leído.

## Cambiar propiedades

Asigne un atributo reactivo y todo lo que lo lee lo sigue. Hay dos cosas que se rechazan o se pasan por alto:

- **Asignar sobre un enlace activo lanza una excepción.** Primero hay que llamar a `unbind()`.
- **Una colección se debe reemplazar, no modificar**, para que cuente como cambiada: `w.items = [*w.items, "new"]`,
  nunca `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` nombra el atributo por su declaración (`Widget.width`, `Label.text`), no por una cadena.

Un enlace **cedente** (yielding) es un valor por defecto que una asignación simple reemplaza en lugar de rechazarla.
Los rótulos traducidos del marcado se enlazan así, y por eso `dialog.ok.text = "~S~ave"` funciona sobre `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

El aspecto de un widget se define con `inline_style` o `merge_style()`; su `style` es calculado y no se puede asignar.

## Los efectos van en `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) ejecuta una función ahora y de nuevo cada vez que cambia lo
que leyó. Eliminar un widget elimina sus efectos, así que un widget que se puede quitar y volver a poner (todo cuadro
de diálogo, toda ventana) los declara en [`mounted()`](../../reference/navkit/widget.md#widgetmounted), que se ejecuta
en cada adjunción. Lo que esté fuera del grafo reactivo (un temporizador, un proceso) se libera en
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Fuera de un bucle en marcha, llame a `settle()` de `navigator.testing` entre un cambio y la lectura de lo que hizo un
efecto.

## Buscar widgets

No hay lenguaje de consultas; el árbol son atributos simples.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Para llegar a | Use |
|---|---|
| un hijo del marcado | su `id` como atributo: `dialog.ok`, `field.entry` |
| el árbol | `widget.children`, `widget.parent` |
| la aplicación | `widget.application` (None hasta que se adjunta) |
| lo que tiene el teclado | `app.focused` |
| el cuadro de diálogo o menú de encima | `app.modal` |
| las ventanas | `desktop.windows()`, `desktop.active_window` |
| los controles de un cuadro de diálogo | `dialog.controls()` |

`Widget.name` es lo que coincide con un selector `#name` en una hoja de estilos; no es un id.

## Foco

[`focus()`](../../reference/navkit/widget.md#widgetfocus) da el teclado a un widget y responde si pudo hacerlo: el
widget debe tener `can_focus`, ser visible, no estar desactivado, estar adjunto y, si hay un cuadro de diálogo encima,
estar dentro de él. `app.focus_next()` y `app.focus_next(reverse=True)` son Tab y Shift+Tab.

**Mueva el foco en la misma llamada que cambia lo que se muestra**, nunca desde un efecto, que solo se ejecuta después
de todo el lote de eventos:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Un cuadro de diálogo o una ventana indica qué control recibe primero el teclado con `first_focus`, en el marcado o
como argumento con nombre.

## Eliminar

`parent.remove(child)` desmonta el hijo y todo lo que hay debajo, ejecuta su `unmounting()`, elimina sus efectos y
quita el foco si estaba dentro. El widget se puede volver a añadir después.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Cerrar ventanas y cuadros de diálogo

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nunca quite a mano un cuadro de diálogo o una ventana de su padre: `close()` además responde a quien lo espera y
activa la siguiente ventana.

## Iniciar cuadros de diálogo desde manejadores

Un manejador que espera un cuadro de diálogo con await congela el programa: retiene el bucle que pintaría el diálogo y
le entregaría sus teclas. Inicie el trabajo con `spawn` y retorne:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` necesita una aplicación en marcha; lanza una excepción en un widget que no está adjunto a una.
