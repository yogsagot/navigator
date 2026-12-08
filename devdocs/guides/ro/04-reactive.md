<!-- source: 6222934c4d1d -->
# Valori reactive

Un atribut reactiv arată ca un atribut obișnuit, dar ține minte cine l-a citit. Schimbați-l și tot ce este derivat
din el devine depășit; widgeturile care l-au desenat se redesenează. Totul se află în
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declarație | Ce este |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | o sursă: o valoare pe care o atribuiți |
| [`computed`](../../reference/navkit/reactive.md#computed) | o valoare derivată din altele, recalculată când este citită după ce acestea se schimbă |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un atribut reactiv al *unei singure instanțe* care urmează o expresie |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un efect secundar rulat din nou după ce intrările sale se schimbă |

## `reactive` și `computed`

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

Orice obiect cu un `__dict__` le poate purta; pe un [`Widget`](../../reference/navkit/widget.md#widget), o schimbare
a oricărui atribut reactiv cere o redesenare. Dați o valoare implicită mutabilă cu `factory=`:
`entries: list = reactive(factory=list)`.

**O scriere este verificată față de adnotare.** `count: int = reactive(0)` refuză un `str` cu
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (un `TypeError`). Adnotați cu `Any` sau
nu adnotați deloc ca să săriți verificarea.

## Colecțiile trebuie înlocuite

O schimbare este observată când atributului i se atribuie o valoare *diferită*. Modificarea pe loc a unei liste și
atribuirea ei înapoi nu schimbă nimic.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## O valoare calculată nu poate scrie

O valoare calculată este pură: poate fi rulată din nou oricând, chiar și în mijlocul unei desenări. Atribuirea unui
atribut reactiv dintr-o valoare calculată ridică [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Folosiți un efect pentru asta.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Legări

`obj.attr = bind(lambda obj: ...)` face ca atributul unei singure instanțe să urmeze o expresie. Expresia primește
obiectul care deține atributul; rulează leneș și rulează din nou doar când s-a schimbat ceva din ce a citit. În
asta se compilează expresiile de proprietăți din marcaj.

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

- **Atribuirea unei valori peste o legare activă ridică o excepție.** Folosiți întâi `unbind()` sau atribuiți un alt
  `bind()` ca s-o înlocuiți.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  și [`peek()`](../../reference/navkit/reactive.md#peek) numesc atributul prin atributul său de clasă
  (`Widget.width`), nu printr-un șir.
- `bind()` pe un atribut care nu este reactiv este pur și simplu stocat: nimic nu urmează expresia. Reprezentarea sa
  (repr), `<unassigned binding ...>`, o dă de gol.
- O proprietate a unui widget prin care widgetul însuși navighează, cum este `path` al unui panou, nu poate fi
  legată: i se atribuie valori pe măsură ce utilizatorul se deplasează. Dați-i în schimb o valoare de pornire.

## Efecte

Un efect rulează o dată imediat (așa află ce citește), apoi din nou după ce se schimbă oricare dintre acele valori.
Rulează **după lotul de evenimente, înainte de desenare**, niciodată în mijlocul unui handler. Poate atribui, poate
citi discul printr-un fir de execuție sau orice altceva.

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

**Efectele își au locul în `mounted()`** pentru orice widget care poate fi eliminat și pus la loc:
[`remove()`](../../reference/navkit/widget.md#widgetremove) eliberează efectele întregului subarbore, iar un widget
pus la loc este montat din nou. `effect()` întoarce un handle a cărui metodă `dispose()` îl oprește mai devreme.

Folosiți [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) ca să citiți o valoare în interiorul unui
efect fără să depindeți de ea, de obicei atributul pe care efectul urmează să-l atribuie.

## Testarea fără aplicație

Fără o buclă care rulează, nimic nu execută efectele aflate în coadă. Un test care schimbă direct un model apelează
[`settle()`](../../reference/navigator/testing.md#settle) înainte de verificări.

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
