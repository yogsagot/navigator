<!-- source: 6222934c4d1d -->
# Reaktivne vrijednosti

Reaktivni atribut izgleda kao običan atribut, ali pamti tko ga je pročitao. Promijenite ga i sve što je iz njega
izvedeno zastarijeva; widgeti koji su ga iscrtali ponovno se iscrtavaju. Sve to nalazi se u
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaracija | Što je |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | izvor: vrijednost koju dodjeljujete |
| [`computed`](../../reference/navkit/reactive.md#computed) | vrijednost izvedena iz drugih, ponovno izračunata kad se pročita nakon što se one promijene |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | reaktivni atribut *jedne instance* koji prati izraz |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | popratni učinak koji se ponovno izvodi nakon što mu se promijene ulazi |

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

Može ih nositi svaki objekt s `__dict__`; na [`Widget`](../../reference/navkit/widget.md#widget) promjena bilo kojeg
reaktivnog atributa traži ponovno iscrtavanje. Promjenjivu zadanu vrijednost zadajte pomoću `factory=`:
`entries: list = reactive(factory=list)`.

**Zapis se provjerava prema anotaciji.** `count: int = reactive(0)` odbija `str` iznimkom
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (to je `TypeError`). Anotirajte kao `Any`
ili nikako da biste preskočili provjeru.

## Kolekcije se moraju zamijeniti

Promjena se primjećuje kad se atributu dodijeli *drukčija* vrijednost. Mijenjanje popisa na mjestu i ponovna
dodjela istog popisa ne mijenjaju ništa.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Izračunata vrijednost ne smije pisati

Izračunata vrijednost (computed) je čista: može se ponovno izvesti u bilo kojem trenutku, čak i usred iscrtavanja.
Dodjela reaktivnom atributu iz nje baca [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Za to
koristite efekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vezanja

`obj.attr = bind(lambda obj: ...)` čini da atribut jedne instance prati izraz. Izraz dobiva objekt kojem atribut
pripada; izvodi se lijeno i ponovno samo kad se promijeni nešto što je pročitao. U to se prevode izrazi svojstava u
označavanju.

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

- **Dodjela vrijednosti preko živog vezanja baca iznimku.** Najprije `unbind()` ili dodijelite drugi `bind()` da
  biste ga zamijenili.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  i [`peek()`](../../reference/navkit/reactive.md#peek) imenuju atribut njegovim atributom klase (`Widget.width`), a
  ne nizom znakova.
- `bind()` na atributu koji nije reaktivan jednostavno se pohrani: ništa ga ne prati. Odaje ga njegov repr,
  `<unassigned binding ...>`.
- Svojstvo po kojem se widget sam kreće, poput putanje ploče `path`, ne može se vezati: dodjeljuje se kako se
  korisnik kreće. Umjesto toga zadajte mu početnu vrijednost.

## Efekti

Efekt se izvodi jednom odmah (tako saznaje što čita), a zatim ponovno nakon što se promijeni bilo koja od tih
vrijednosti. Izvodi se **nakon skupine događaja, prije iscrtavanja**, nikad usred rukovatelja. Smije dodjeljivati,
čitati disk preko niti ili bilo što drugo.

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

**Efekti pripadaju u `mounted()`** za svaki widget koji se može ukloniti i vratiti:
[`remove()`](../../reference/navkit/widget.md#widgetremove) uklanja efekte cijelog podstabla, a vraćeni se widget
ponovno montira. `effect()` vraća ručku čiji `dispose()` ga zaustavlja ranije.

Pomoću [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) pročitajte vrijednost unutar efekta, a da
efekt ne ovisi o njoj, obično atribut koji efekt upravo namjerava dodijeliti.

## Testiranje bez aplikacije

Kad nijedna petlja nije pokrenuta, ništa ne izvodi efekte u redu čekanja. Test koji izravno mijenja model poziva
[`settle()`](../../reference/navigator/testing.md#settle) prije provjere.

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
