<!-- source: 6222934c4d1d -->
# Valors reactius

Un atribut reactiu sembla un atribut normal, però recorda qui l'ha llegit. Canvieu-lo, i tot el que se'n deriva queda
desfasat; els ginys que l'han pintat es repinten. Tot plegat viu a
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaració | Què és |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | una font: un valor que assigneu |
| [`computed`](../../reference/navkit/reactive.md#computed) | un valor derivat d'altres, que es recalcula quan es llegeix després que aquests canviïn |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un atribut reactiu d'*una sola instància* que segueix una expressió |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un efecte secundari que es torna a executar quan canvien les seves entrades |

## `reactive` i `computed`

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

Qualsevol objecte amb `__dict__` els pot portar; en un [`Widget`](../../reference/navkit/widget.md#widget), un canvi
en qualsevol atribut reactiu demana un repintat. Doneu un valor per defecte mutable amb `factory=`:
`entries: list = reactive(factory=list)`.

**Una escriptura es comprova contra l'anotació.** `count: int = reactive(0)` rebutja un `str` amb
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (un `TypeError`). Anoteu-lo com a `Any`, o
no l'anoteu, per evitar la comprovació.

## Les col·leccions s'han de substituir

Un canvi es detecta quan a l'atribut se li assigna un valor *diferent*. Modificar una llista al seu lloc i tornar-la
a assignar no canvia res.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Un valor calculat no pot escriure

Un valor calculat és pur: es pot tornar a executar en qualsevol moment, fins i tot enmig d'un pintat. Assignar un
atribut reactiu des d'un valor calculat llança [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Per a això feu servir un
efecte.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vinculacions

`obj.attr = bind(lambda obj: ...)` fa que l'atribut d'una sola instància segueixi una expressió. L'expressió rep
l'objecte propietari de l'atribut; s'executa de manera mandrosa i només es torna a executar quan ha canviat alguna
cosa que ha llegit. Això és el que generen les expressions de propietat del marcatge.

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

- **Assignar un valor per sobre d'una vinculació activa llança una excepció.** Primer `unbind()`, o assigneu-hi un
  altre `bind()` per substituir-la.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  i [`peek()`](../../reference/navkit/reactive.md#peek) designen l'atribut pel seu atribut de classe
  (`Widget.width`), no per una cadena.
- `bind()` sobre un atribut que no és reactiu simplement es desa: no segueix res. El seu repr,
  `<unassigned binding ...>`, ho delata.
- Una propietat d'un giny per la qual navega el mateix giny, com el `path` d'un plafó, no es pot vincular: s'assigna
  a mesura que l'usuari es mou. Doneu-li en canvi un valor inicial.

## Efectes

Un efecte s'executa una vegada immediatament (així és com aprèn què llegeix) i després de nou quan canvia qualsevol
d'aquests valors. S'executa **després del lot d'esdeveniments, abans del pintat**, mai enmig d'un gestor. Pot
assignar, llegir el disc per mitjà d'un fil, o qualsevol altra cosa.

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

**Els efectes van a `mounted()`** en qualsevol giny que es pugui treure i tornar a posar:
[`remove()`](../../reference/navkit/widget.md#widgetremove) elimina els efectes de tot el subarbre, i un giny que es
torna a posar es torna a muntar. `effect()` retorna un descriptor amb `dispose()`, que l'atura abans.

Feu servir [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) per llegir un valor dins d'un efecte
sense dependre'n, normalment l'atribut que l'efecte està a punt d'assignar.

## Proves sense aplicació

Sense cap bucle en marxa, res no executa els efectes de la cua. Una prova que canvia un model directament crida
[`settle()`](../../reference/navigator/testing.md#settle) abans de comprovar.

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
