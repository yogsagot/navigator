<!-- source: 6222934c4d1d -->
# Reaktiva värden

Ett reaktivt attribut ser ut som ett vanligt attribut men minns vem som läste det. Ändra det, och allt som härleds
ur det är inaktuellt; widgetarna som ritade det ritas om. Allt detta finns i
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaration | Vad det är |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | en källa: ett värde som du tilldelar |
| [`computed`](../../reference/navkit/reactive.md#computed) | ett värde härlett ur andra, omräknat när det läses efter att de har ändrats |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | ett reaktivt attribut hos *en enda instans* som följer ett uttryck |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | en sidoeffekt som körs om efter att dess indata har ändrats |

## `reactive` och `computed`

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

Alla objekt med en `__dict__` kan bära dem; på en [`Widget`](../../reference/navkit/widget.md#widget) begär en
ändring av något reaktivt attribut en omritning. Ange ett föränderligt standardvärde med `factory=`:
`entries: list = reactive(factory=list)`.

**En skrivning kontrolleras mot typannoteringen.** `count: int = reactive(0)` vägrar en `str` med
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (en `TypeError`). Annotera som `Any`,
eller inte alls, för att hoppa över kontrollen.

## Samlingar måste ersättas

En ändring märks när attributet tilldelas ett *annat* värde. Att ändra en lista på plats och tilldela tillbaka den
ändrar ingenting.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Ett beräknat värde får inte skriva

Ett beräknat värde är rent: det kan köras om när som helst, till och med mitt i en ritning. Att tilldela ett
reaktivt attribut inifrån ett sådant kastar [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Använd en effekt för det.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindningar

`obj.attr = bind(lambda obj: ...)` får ett attribut hos en enda instans att följa ett uttryck. Uttrycket får objektet som äger
attributet; det körs lat och körs om bara när något som det läste har ändrats. Det är detta som märkspråkets
egenskapsuttryck kompileras till.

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

- **Att tilldela ett värde över en levande bindning kastar ett undantag.** Anropa `unbind()` först, eller tilldela
  en annan `bind()` för att ersätta den.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  och [`peek()`](../../reference/navkit/reactive.md#peek) anger attributet med dess klassattribut (`Widget.width`),
  inte med en sträng.
- `bind()` på ett attribut som inte är reaktivt lagras bara: ingenting följer. Dess repr,
  `<unassigned binding ...>`, avslöjar det.
- En widgetegenskap som widgeten själv navigerar, som en panels `path`, kan inte bindas: den tilldelas när
  användaren förflyttar sig. Ge den ett startvärde i stället.

## Effekter

En effekt körs en gång direkt (det är så den lär sig vad den läser), och sedan igen efter att något av de värdena
har ändrats. Den körs **efter omgången av händelser, före ritningen**, aldrig mitt i en hanterare. Den får tilldela,
läsa disken via en tråd eller göra vad som helst annat.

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

**Effekter hör hemma i `mounted()`** för varje widget som kan tas bort och sättas tillbaka:
[`remove()`](../../reference/navkit/widget.md#widgetremove) gör sig av med effekterna i hela underträdet, och en
widget som sätts tillbaka monteras igen. `effect()` returnerar ett handtag vars `dispose()` stoppar den tidigare.

Använd [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) för att läsa ett värde inuti en effekt utan
att bero på det, typiskt det attribut som effekten ska tilldela.

## Att testa utan ett program

När ingen loop körs är det ingenting som kör de köade effekterna. Ett test som ändrar en modell direkt anropar
[`settle()`](../../reference/navigator/testing.md#settle) innan det kontrollerar.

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
