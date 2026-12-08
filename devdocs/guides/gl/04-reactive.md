<!-- source: 6222934c4d1d -->
# Valores reactivos

Un atributo reactivo parece un atributo simple pero lembra quen o leu. Cámbieo, e todo o que se deriva del queda
desfasado; os widgets que o pintaron repíntanse. Todo isto vive en
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaración | Que é |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | unha orixe: un valor que vostede asigna |
| [`computed`](../../reference/navkit/reactive.md#computed) | un valor derivado doutros, recalculado ao lelo despois de que eses cambien |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un atributo reactivo dunha *soa instancia* que segue unha expresión |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un efecto secundario que se volve executar despois de que cambien as súas entradas |

## `reactive` e `computed`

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

Calquera obxecto cun `__dict__` pode levalos; nun [`Widget`](../../reference/navkit/widget.md#widget), un cambio en
calquera atributo reactivo pide un repintado. Dea un valor predeterminado mutable con `factory=`:
`entries: list = reactive(factory=list)`.

**Unha escritura compróbase contra a anotación.** `count: int = reactive(0)` rexeita un `str` con
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (un `TypeError`). Anote como `Any`, ou non
anote, para omitir a comprobación.

## As coleccións deben substituírse

Un cambio nótase cando ao atributo se lle asigna un valor *distinto*. Modificar unha lista no sitio e asignala de
novo non cambia nada.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Un valor calculado non pode escribir

Un valor calculado é puro: pode volver executarse en calquera momento, mesmo no medio dun pintado. Asignar un
atributo reactivo desde el lanza [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Use un efecto
para iso.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vinculacións

`obj.attr = bind(lambda obj: ...)` fai que o atributo dunha instancia siga unha expresión. A expresión recibe o
obxecto dono do atributo; execútase de forma preguiceira e só volve executarse cando cambiou algo que leu. As expresións de
propiedades do marcado compílanse a isto.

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

- **Asignar un valor sobre unha vinculación activa lanza unha excepción.** Primeiro `unbind()`, ou asigne outro
  `bind()` para substituíla.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  e [`peek()`](../../reference/navkit/reactive.md#peek) nomean o atributo polo seu atributo de clase
  (`Widget.width`), non por unha cadea.
- `bind()` sobre un atributo que non é reactivo simplemente gárdase: nada o segue. A súa repr,
  `<unassigned binding ...>`, delátao.
- Unha propiedade dun widget pola que navega o propio widget, como o `path` dun panel, non se pode vincular:
  asígnase segundo se move o usuario. Dea no seu lugar un valor inicial.

## Efectos

Un efecto execútase unha vez de inmediato (así aprende o que le) e de novo despois de que cambie calquera deses
valores. Execútase **despois do lote de eventos, antes do pintado**, nunca no medio dun manexador. Pode asignar, ler
o disco a través dun fío ou calquera outra cousa.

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

**Os efectos van en `mounted()`** para calquera widget que se poida eliminar e volver poñer:
[`remove()`](../../reference/navkit/widget.md#widgetremove) elimina os efectos de toda a subárbore, e un widget que
se volve poñer móntase de novo. `effect()` devolve un identificador cuxo `dispose()` o detén antes.

Use [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) para ler un valor dentro dun efecto sen
depender del, normalmente o atributo que o efecto está a piques de asignar.

## Probar sen aplicación

Sen ningún bucle en marcha, nada vacía a cola de efectos. Unha proba que cambia un modelo directamente chama a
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
