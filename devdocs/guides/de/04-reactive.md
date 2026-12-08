<!-- source: 6222934c4d1d -->
# Reaktive Werte

Ein reaktives Attribut sieht aus wie ein einfaches Attribut, merkt sich aber, wer es gelesen hat. Ändern Sie es, und
alles, was davon abgeleitet ist, ist veraltet; die Widgets, die es gezeichnet haben, zeichnen sich neu. All das liegt
in [`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaration | Was sie ist |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | eine Quelle: ein Wert, den Sie zuweisen |
| [`computed`](../../reference/navkit/reactive.md#computed) | ein aus anderen abgeleiteter Wert, der beim Lesen neu berechnet wird, nachdem sie sich geändert haben |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | ein reaktives Attribut *einer einzelnen Instanz*, das einem Ausdruck folgt |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | ein Seiteneffekt, der erneut ausgeführt wird, nachdem sich seine Eingaben geändert haben |

## `reactive` und `computed`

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

Jedes Objekt mit einem `__dict__` kann sie tragen; bei einem [`Widget`](../../reference/navkit/widget.md#widget)
fordert eine Änderung eines beliebigen reaktiven Attributs ein Neuzeichnen an. Einen veränderlichen Standardwert
geben Sie mit `factory=` an: `entries: list = reactive(factory=list)`.

**Ein Schreibzugriff wird gegen die Annotation geprüft.** `count: int = reactive(0)` weist einen `str` mit
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (einem `TypeError`) ab. Annotieren Sie mit
`Any` oder gar nicht, um die Prüfung zu umgehen.

## Collections müssen ersetzt werden

Eine Änderung wird bemerkt, wenn dem Attribut ein *anderer* Wert zugewiesen wird. Eine Liste an Ort und Stelle zu
verändern und sie wieder zuzuweisen, ändert nichts.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Ein berechneter Wert darf nicht schreiben

Ein berechneter Wert (computed) ist rein: Er kann jederzeit erneut ausgeführt werden, sogar mitten im Zeichnen. Ein
reaktives Attribut aus ihm heraus zuzuweisen, löst [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)
aus. Verwenden Sie dafür einen Effekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindungen

`obj.attr = bind(lambda obj: ...)` lässt das Attribut einer einzelnen Instanz einem Ausdruck folgen. Der Ausdruck
erhält das Objekt, dem das Attribut gehört; er wird verzögert ausgewertet und nur dann erneut ausgeführt, wenn sich
etwas geändert hat, das er gelesen hat. Dazu werden die Eigenschaftsausdrücke des Markups kompiliert.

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

- **Einen Wert über eine aktive Bindung zuzuweisen, löst eine Ausnahme aus.** Lösen Sie zuerst die Bindung mit
  `unbind()`, oder weisen Sie ein anderes `bind()` zu, um sie zu ersetzen.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  und [`peek()`](../../reference/navkit/reactive.md#peek) benennen das Attribut über sein Klassenattribut
  (`Widget.width`), nicht über eine Zeichenkette.
- `bind()` auf einem Attribut, das nicht reaktiv ist, wird einfach gespeichert: Nichts folgt. Seine Repräsentation,
  `<unassigned binding ...>`, verrät das.
- Eine Widget-Eigenschaft, durch die das Widget selbst navigiert, etwa der `path` eines Panels, kann nicht gebunden
  werden: Sie wird zugewiesen, während der Benutzer sich bewegt. Geben Sie ihr stattdessen einen Startwert.

## Effekte

Ein Effekt wird einmal sofort ausgeführt (so erfährt er, was er liest), dann erneut, nachdem sich einer dieser Werte
geändert hat. Er läuft **nach dem Stapel von Ereignissen, vor dem Zeichnen**, niemals mitten in einem Handler. Er darf
zuweisen, über einen Thread vom Datenträger lesen oder sonst etwas tun.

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

**Effekte gehören in `mounted()`** bei jedem Widget, das entfernt und wieder eingesetzt werden kann:
[`remove()`](../../reference/navkit/widget.md#widgetremove) entsorgt die Effekte des ganzen Teilbaums, und ein wieder
eingesetztes Widget wird erneut eingehängt. `effect()` gibt ein Handle zurück, dessen `dispose()` ihn früher stoppt.

Verwenden Sie [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), um innerhalb eines Effekts einen
Wert zu lesen, ohne von ihm abzuhängen, typischerweise das Attribut, das der Effekt gleich zuweisen wird.

## Testen ohne Anwendung

Läuft keine Schleife, führt niemand die eingereihten Effekte aus. Ein Test, der ein Modell direkt ändert, ruft vor
dem Prüfen [`settle()`](../../reference/navigator/testing.md#settle) auf.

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
