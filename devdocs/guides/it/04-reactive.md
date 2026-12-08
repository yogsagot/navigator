<!-- source: 6222934c4d1d -->
# Valori reattivi

Un attributo reattivo sembra un attributo normale, ma ricorda chi lo ha letto. Se lo cambi, tutto ciò che ne deriva
diventa non aggiornato; i widget che lo hanno disegnato si ridisegnano. Tutto questo si trova in
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Dichiarazione | Che cos'è |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | una sorgente: un valore che assegni tu |
| [`computed`](../../reference/navkit/reactive.md#computed) | un valore derivato da altri, ricalcolato quando viene letto dopo che questi sono cambiati |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | un attributo reattivo di *una sola istanza* che segue un'espressione |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | un effetto collaterale rieseguito dopo che i suoi input cambiano |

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

Qualsiasi oggetto con un `__dict__` può averli; su un [`Widget`](../../reference/navkit/widget.md#widget), la
modifica di un qualunque attributo reattivo chiede un ridisegno. Un valore predefinito mutabile si dà con
`factory=`: `entries: list = reactive(factory=list)`.

**Una scrittura viene verificata rispetto all'annotazione.** `count: int = reactive(0)` rifiuta una `str` con
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (un `TypeError`). Annota con `Any`, o non
annotare affatto, per saltare il controllo.

## Le collezioni vanno sostituite

Una modifica viene notata quando all'attributo si assegna un valore *diverso*. Modificare una lista sul posto e
riassegnarla non cambia nulla.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Un valore calcolato non può scrivere

Un valore calcolato è puro: può essere rieseguito in qualsiasi momento, anche a metà di un disegno. Assegnare un
attributo reattivo da dentro di esso solleva [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Per questo usa un effetto.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Binding

`obj.attr = bind(lambda obj: ...)` fa sì che l'attributo di una sola istanza segua un'espressione. L'espressione
riceve l'oggetto che possiede l'attributo; viene eseguita in modo pigro e rieseguita solo quando qualcosa che ha
letto è cambiato. È ciò in cui si compilano le espressioni delle proprietà del markup.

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

- **Assegnare un valore sopra un binding attivo solleva un'eccezione.** Prima chiama `unbind()`, oppure assegna un
  altro `bind()` per sostituirlo.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  e [`peek()`](../../reference/navkit/reactive.md#peek) indicano l'attributo con il suo attributo di classe
  (`Widget.width`), non con una stringa.
- Un `bind()` su un attributo che non è reattivo viene semplicemente memorizzato: nulla lo segue. Lo rivela la sua
  repr, `<unassigned binding ...>`.
- Una proprietà di un widget su cui il widget stesso naviga, come il `path` di un pannello, non può essere
  collegata: viene assegnata man mano che l'utente si sposta. Dalle invece un valore iniziale.

## Effetti

Un effetto viene eseguito subito una volta (così scopre che cosa legge), poi di nuovo dopo che uno qualsiasi di
quei valori cambia. Viene eseguito **dopo il lotto di eventi, prima del disegno**, mai a metà di un gestore. Può
assegnare, leggere il disco tramite un thread o fare qualsiasi altra cosa.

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

**Gli effetti vanno in `mounted()`** per ogni widget che può essere rimosso e rimesso al suo posto:
[`remove()`](../../reference/navkit/widget.md#widgetremove) elimina gli effetti dell'intero sottoalbero, e un widget
rimesso al suo posto viene montato di nuovo. `effect()` restituisce un handle il cui `dispose()` lo ferma prima.

Usa [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) per leggere un valore dentro un effetto senza
dipenderne, di solito l'attributo che l'effetto sta per assegnare.

## Test senza un'applicazione

Se nessun ciclo è in esecuzione, nessuno esegue gli effetti in coda. Un test che modifica direttamente un modello
chiama [`settle()`](../../reference/navigator/testing.md#settle) prima delle verifiche.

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
