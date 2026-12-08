<!-- source: 6222934c4d1d -->
# Reaktive værdier

En reaktiv attribut ligner en almindelig attribut, men husker, hvem der har læst den. Ændr den, og alt, der er afledt
af den, er forældet; de widgets, der tegnede den, gentegnes. Det hele findes i
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Erklæring | Hvad det er |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | en kilde: en værdi, du tildeler |
| [`computed`](../../reference/navkit/reactive.md#computed) | en værdi afledt af andre, genberegnet, når den læses, efter at de har ændret sig |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | en reaktiv attribut på *én instans*, der følger et udtryk |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | en sideeffekt, der køres igen, efter at dens input har ændret sig |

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

Ethvert objekt med en `__dict__` kan bære dem; på en [`Widget`](../../reference/navkit/widget.md#widget) beder en
ændring af en hvilken som helst reaktiv attribut om en gentegning. Angiv en foranderlig standardværdi med `factory=`:
`entries: list = reactive(factory=list)`.

**En skrivning kontrolleres mod annotationen.** `count: int = reactive(0)` afviser en `str` med
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (en `TypeError`). Annotér som `Any`, eller
slet ikke, for at springe kontrollen over.

## Samlinger skal erstattes

En ændring bemærkes, når attributten tildeles en *anden* værdi. At ændre en liste på stedet og tildele den tilbage
ændrer intet.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## En computed må ikke skrive

En computed er ren: den kan køres igen når som helst, selv midt i en tegning. At tildele en reaktiv attribut fra en
computed rejser [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Brug en effekt til det.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindinger

`obj.attr = bind(lambda obj: ...)` får én instans' attribut til at følge et udtryk. Udtrykket får det objekt, der ejer
attributten; det køres dovent og kun igen, når noget, det har læst, har ændret sig. Det er dét, markups
egenskabsudtryk kompileres til.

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

- **At tildele en værdi over en aktiv binding rejser en undtagelse.** Kald `unbind()` først, eller tildel en anden
  `bind()` for at erstatte den.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  og [`peek()`](../../reference/navkit/reactive.md#peek) angiver attributten ved dens klasseattribut
  (`Widget.width`), ikke ved en streng.
- `bind()` på en attribut, der ikke er reaktiv, gemmes blot: intet følger. Dens repr,
  `<unassigned binding ...>`, afslører det.
- En widgetegenskab, som widgetten selv navigerer, såsom et panels `path`, kan ikke bindes: den tildeles, efterhånden
  som brugeren flytter sig. Giv den i stedet en startværdi.

## Effekter

En effekt kører én gang med det samme (sådan lærer den, hvad den læser) og derefter igen, når en af disse værdier
ændres. Den kører **efter batchen af hændelser, før tegningen**, aldrig midt i en handler. Den må tildele, læse
disken via en tråd eller hvad som helst andet.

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

**Effekter hører hjemme i `mounted()`** for enhver widget, der kan fjernes og sættes tilbage:
[`remove()`](../../reference/navkit/widget.md#widgetremove) nedlægger effekterne i hele undertræet, og en widget, der
sættes tilbage, monteres igen. `effect()` returnerer et håndtag, hvis `dispose()` stopper den tidligere.

Brug [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) til at læse en værdi inde i en effekt uden at
afhænge af den, typisk den attribut, effekten er ved at tildele.

## Test uden et program

Når ingen løkke kører, er der intet, der tømmer de effekter, der står i kø. En test, der ændrer en model direkte,
kalder [`settle()`](../../reference/navigator/testing.md#settle), før den kontrollerer.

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
