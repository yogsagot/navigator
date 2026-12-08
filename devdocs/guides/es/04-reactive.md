<!-- source: 6222934c4d1d -->
# Valores reactivos

Un atributo reactivo parece un atributo normal, pero recuerda quién lo ha leído. Si cambia, todo lo que se deriva
de él queda desfasado, y los widgets que lo pintaron se repintan. Todo ello vive en
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaración | Qué es |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | una fuente: un valor que se asigna |
| [`computed`](../../reference/navkit/reactive.md#computed) | un valor derivado de otros, que se recalcula al leerlo después de que estos cambien |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un atributo reactivo de *una sola instancia* que sigue a una expresión |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un efecto secundario que se vuelve a ejecutar cuando cambian sus entradas |

## `reactive` y `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Cualquier objeto con `__dict__` puede tenerlos; en un [`Widget`](../../reference/navkit/widget.md#widget), cualquier
cambio de un atributo reactivo pide un repintado. Un valor por defecto mutable se da con `factory=`:
`entries: list = reactive(factory=list)`.

**Cada escritura se comprueba contra la anotación.** `count: int = reactive(0)` rechaza un `str` con
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (un `TypeError`). Anote `Any`, o no anote
nada, para omitir la comprobación.

## Las colecciones deben reemplazarse

Un cambio se detecta cuando al atributo se le asigna un valor *distinto*. Modificar una lista en su sitio y
volver a asignarla no cambia nada.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Un valor calculado no puede escribir

Un valor calculado es puro: puede volver a ejecutarse en cualquier momento, incluso en mitad de un pintado. Asignar
un atributo reactivo desde uno lanza [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Para eso,
use un efecto.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Enlaces

`obj.attr = bind(lambda obj: ...)` hace que el atributo de una instancia siga a una expresión. La expresión recibe
el objeto dueño del atributo; se ejecuta de forma perezosa y solo vuelve a ejecutarse cuando ha cambiado algo de lo
que leyó. Esto es en lo que se compilan las expresiones de propiedades del marcado.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Asignar un valor sobre un enlace activo lanza una excepción.** Primero `unbind()`, o asigne otro `bind()` para
  sustituirlo.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  y [`peek()`](../../reference/navkit/reactive.md#peek) nombran el atributo por su atributo de clase
  (`Widget.width`), no con una cadena.
- `bind()` sobre un atributo que no es reactivo simplemente se guarda: nada lo sigue. Su repr,
  `<unassigned binding ...>`, lo delata.
- Una propiedad de un widget por la que el propio widget navega, como el `path` de un panel, no puede enlazarse: se
  asigna a medida que el usuario se mueve. En su lugar, dele un valor inicial.

## Efectos

Un efecto se ejecuta una vez en el acto (así averigua qué lee) y de nuevo después de que cambie cualquiera de esos
valores. Se ejecuta **después del lote de eventos, antes del pintado**, nunca en mitad de un manejador. Puede
asignar, leer el disco a través de un hilo o cualquier otra cosa.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Los efectos van en `mounted()`** en todo widget que pueda quitarse y volver a ponerse:
[`remove()`](../../reference/navkit/widget.md#widgetremove) elimina los efectos de todo el subárbol, y un widget que
se vuelve a poner se monta de nuevo. `effect()` devuelve un objeto cuyo `dispose()` lo detiene antes.

Use [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) para leer un valor dentro de un efecto sin
depender de él; normalmente, el atributo que el efecto está a punto de asignar.

## Pruebas sin aplicación

Sin un bucle en marcha, nada vacía los efectos en cola. Una prueba que cambia un modelo directamente llama a
[`settle()`](../../reference/navigator/testing.md#settle) antes de comprobar.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
