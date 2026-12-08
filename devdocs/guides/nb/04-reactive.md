<!-- source: 6222934c4d1d -->
# Reaktive verdier

Et reaktivt attributt ser ut som et vanlig attributt, men husker hvem som leste det. Endre det, og alt som er
avledet fra det, er utdatert; widgetene som tegnet det, tegnes på nytt. Alt dette ligger i
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarasjon | Hva det er |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | en kilde: en verdi du tilordner |
| [`computed`](../../reference/navkit/reactive.md#computed) | en verdi avledet fra andre, beregnet på nytt når den leses etter at de har endret seg |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | et reaktivt attributt på *én instans* som følger et uttrykk |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | en sideeffekt som kjøres på nytt etter at inndataene endres |

## `reactive` og `computed`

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

Ethvert objekt med en `__dict__` kan ha dem; på en [`Widget`](../../reference/navkit/widget.md#widget) ber en
endring av et hvilket som helst reaktivt attributt om omtegning. Gi en muterbar standardverdi med `factory=`:
`entries: list = reactive(factory=list)`.

**En skriving kontrolleres mot typeannotasjonen.** `count: int = reactive(0)` avviser en `str` med
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (en `TypeError`). Annoter som `Any`,
eller ikke i det hele tatt, for å hoppe over kontrollen.

## Samlinger må erstattes

En endring merkes når attributtet tilordnes en *annen* verdi. Å endre en liste på stedet og tilordne den tilbake
endrer ingenting.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## En beregnet verdi kan ikke skrive

En beregnet verdi er ren: den kan kjøres på nytt når som helst, til og med midt i en tegning. Å tilordne et reaktivt
attributt fra en slik kaster [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Bruk en effekt
til det.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindinger

`obj.attr = bind(lambda obj: ...)` får én instans' attributt til å følge et uttrykk. Uttrykket får objektet som eier
attributtet; det kjøres lat og kjøres på nytt bare når noe det leste, har endret seg. Det er dette egenskapsuttrykk
i markering kompileres til.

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

- **Å tilordne en verdi over en levende binding kaster et unntak.** Kall `unbind()` først, eller tilordne en annen
  `bind()` for å erstatte den.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  og [`peek()`](../../reference/navkit/reactive.md#peek) navngir attributtet med klasseattributtet
  (`Widget.width`), ikke med en streng.
- `bind()` på et attributt som ikke er reaktivt, blir bare lagret: ingenting følger. Representasjonen,
  `<unassigned binding ...>`, avslører det.
- En widgetegenskap som widgeten selv navigerer, for eksempel et panels `path`, kan ikke bindes: den tilordnes
  etter hvert som brukeren flytter seg. Gi den heller en startverdi.

## Effekter

En effekt kjøres én gang med en gang (slik lærer den hva den leser), og så igjen etter at noen av de verdiene
endres. Den kjøres **etter bunten med hendelser, før tegningen**, aldri midt i en behandler. Den kan tilordne, lese
disken gjennom en tråd, eller hva som helst annet.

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

**Effekter hører hjemme i `mounted()`** for enhver widget som kan fjernes og settes tilbake:
[`remove()`](../../reference/navkit/widget.md#widgetremove) avvikler effektene i hele undertreet, og en widget som
settes tilbake, monteres på nytt. `effect()` returnerer et håndtak der `dispose()` stopper den tidligere.

Bruk [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) for å lese en verdi inne i en effekt uten å
bli avhengig av den, typisk attributtet effekten er i ferd med å tilordne.

## Testing uten et program

Når ingen løkke kjører, er det ingenting som tømmer effektene i køen. En test som endrer en modell direkte, kaller
[`settle()`](../../reference/navigator/testing.md#settle) før den kontrollerer.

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
