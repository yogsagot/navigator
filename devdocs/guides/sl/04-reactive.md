<!-- source: 6222934c4d1d -->
# Reaktivne vrednosti

Reaktiven atribut je videti kot navaden atribut, a si zapomni, kdo ga je prebral. Spremenite ga in vse, kar je izpeljano iz njega, je zastarelo; gradniki, ki so ga izrisali, se ponovno izrišejo. Vse to je v [`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaracija | Kaj je |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | vir: vrednost, ki jo priredite |
| [`computed`](../../reference/navkit/reactive.md#computed) | vrednost, izpeljana iz drugih, ponovno izračunana ob branju, potem ko se te spremenijo |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | reaktiven atribut *enega primerka*, ki sledi izrazu |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | stranski učinek, ki se znova izvede, ko se spremenijo njegovi vhodi |

## `reactive` in `computed`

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

Nosi jih lahko vsak objekt z `__dict__`; pri gradniku [`Widget`](../../reference/navkit/widget.md#widget) sprememba kateregakoli reaktivnega atributa zahteva ponovni izris. Spremenljivo privzeto vrednost podajte s `factory=`: `entries: list = reactive(factory=list)`.

**Zapis se preveri glede na anotacijo.** `count: int = reactive(0)` zavrne `str` z [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`). Če želite preverjanje izpustiti, uporabite anotacijo `Any` ali pa anotacije sploh ne napišite.

## Zbirke je treba zamenjati

Sprememba se opazi, ko se atributu priredi *drugačna* vrednost. Če seznam spremenite na mestu in ga priredite nazaj, se ne spremeni nič.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Izračunana vrednost ne sme pisati

Izračunana vrednost je čista: lahko se znova izvede kadarkoli, celo sredi izrisa. Prireditev reaktivnemu atributu iz nje sproži [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Za to uporabite učinek.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vezave

`obj.attr = bind(lambda obj: ...)` poskrbi, da atribut enega primerka sledi izrazu. Izraz prejme objekt, ki mu atribut pripada; izvede se leno in znova le, ko se spremeni kaj, kar je prebral. V to se prevedejo izrazi lastnosti v oznakah.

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

- **Prireditev vrednosti čez živo vezavo sproži izjemo.** Najprej pokličite `unbind()` ali priredite drug `bind()`, ki jo zamenja.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) in [`peek()`](../../reference/navkit/reactive.md#peek) atribut poimenujejo z njegovim atributom razreda (`Widget.width`), ne z nizom.
- `bind()` na atributu, ki ni reaktiven, se preprosto shrani: nič mu ne sledi. To izda njegov repr, `<unassigned binding ...>`.
- Lastnosti gradnika, po kateri se gradnik sam premika, kot je `path` plošče, ni mogoče vezati: prireja se ji, ko se uporabnik premika. Namesto tega ji dajte začetno vrednost.

## Učinki

Učinek se takoj izvede enkrat (tako izve, kaj bere), nato pa znova, ko se katera od teh vrednosti spremeni. Izvede se **po paketu dogodkov, pred izrisom**, nikoli sredi obravnavalnika. Sme prirejati, brati z diska prek niti ali karkoli drugega.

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

**Učinki sodijo v `mounted()`** pri vsakem gradniku, ki ga je mogoče odstraniti in vrniti: [`remove()`](../../reference/navkit/widget.md#widgetremove) odstrani učinke celotnega poddrevesa, vrnjeni gradnik pa se znova vpne. `effect()` vrne ročaj, katerega `dispose()` ga ustavi prej.

Z [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) preberete vrednost znotraj učinka, ne da bi bil od nje odvisen, navadno atribut, ki ga bo učinek pravkar priredil.

## Testiranje brez aplikacije

Kadar ne teče nobena zanka, ničesar ne izvede učinkov v vrsti. Test, ki model spreminja neposredno, pred preverjanjem pokliče [`settle()`](../../reference/navigator/testing.md#settle).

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
