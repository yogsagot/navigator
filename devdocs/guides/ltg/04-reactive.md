<!-- source: 6222934c4d1d -->
# Reaktivys vierteibys

Reaktivs atributs izaskota kai parosts atributs, a atguodoj, kas jū ir laseis. Izmaini jū, i vyss, kas nu juo
atvasynuots, vairs nav aktuals; lūgreiki, kas jū zeimēja, puorzeimejās. Vyss tys dzeivoj
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaraceja | Kas tei ir |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | olūts: vierteiba, kuru tu pīškir |
| [`computed`](../../reference/navkit/reactive.md#computed) | vierteiba, atvasynuota nu cytom, puorrēkinuota, kod jū las piec tuo, kai tuos ir mainejušuos |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *vīnys instancis* reaktivs atributs, kurs seko izteiksmei |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | blaknis efekts, kū palaiž vēļreiz, kod juo īvoddati ir mainejušīs |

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

Jūs var nest kotrs objekts ar `__dict__`; [`Widget`](../../reference/navkit/widget.md#widget) objektā kotra reaktiva atributa
izmaiņa prosa puorzeimēšonu. Maineigu nūklusiejuma vierteibu dūd ar `factory=`:
`entries: list = reactive(factory=list)`.

**Īrakstu puorbauda pret anotaceju.** `count: int = reactive(0)` nūraida `str` ar
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (tys ir `TypeError`). Anotej kai `Any` voi
nimoz naanotej, kab puorbaudis nabyutu.

## Kolekcejis juonūmaina

Izmaiņu pamona, kod atributam pīškir *cytu* vierteibu. Ka sarokstu maina iz vītys i pīškir jū atpakaļ, nikas
nasamaina.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Aprēķinuota vierteiba narakstoj

Aprēķinuota vierteiba ir teira: jū var puorrēkinuot jebkurā brīdī, pat zeimēšonys vydā. Ka nu juos pīškir reaktivu
atributu, tiek izmasts [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Tam lītoj efektu.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Pīsaistis

`obj.attr = bind(lambda obj: ...)` lyks vīnys instancis atributam sekuot izteiksmei. Izteiksme sajam objektu, kuram
pīder atributs; jei struoduoj slinki i struoduoj vēļreiz tikai tod, kod kas nu tuo, kū jei laseja, ir maineits. Itymā
kompilejās īzeimēšonys eipašeibu izteiksmis.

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

- **Vierteibys pīškiršona viers dzeivys pīsaistis izmat izjāmumu.** Vyspyrms `unbind()`, voi pīškir cytu `bind()`,
  kab jū aizvītuotu.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  i [`peek()`](../../reference/navkit/reactive.md#peek) nūsauc atributu ar juo klasis atributu (`Widget.width`), na
  ar virkni.
- `bind()` iz atributa, kurs nav reaktivs, tiek vīnkuorši saglobuots: nikas naseko. Juo repr,
  `<unassigned binding ...>`, tū atkluoj.
- Lūgreika eipašeibu, pa kuru lūgreiks pats puorvītojās, pīvadumam paneļa `path`, navar pīsaisteit: jū pīškir, kod
  lītuotuojs puorvītojās. Tuo vītā dūd jai suokuma vierteibu.

## Efekti

Efekts struoduoj vīnu reizi uzreiz (tai jis uzzyna, kū las), tod vēļreiz piec tuo, kai kaida nu tom vierteibom
ir izamainejuse. Jis struoduoj **piec nūtykumu paketis, pyrms zeimēšonys**, nikod apstruoduotuoja vydā. Jis var pīškiert, laseit
disku cauri pavadīņam voi dareit kū cytu.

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

**Efektim vīta ir `mounted()`** kotram lūgreikam, kuru var nūjimt i lykt atpakaļ:
[`remove()`](../../reference/navkit/widget.md#widgetremove) nūvuoc vysa zarkūka efektus, a atpakaļ lykts lūgreiks
tiek montāts vēļreiz. `effect()` atdūd rūkturi, kura `dispose()` jū aptur agruok.

Lītoj [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), kab efekta vydā izlaseitu vierteibu,
naatkaraidams nu juos, parostai tū atributu, kuru efekts tyuleņ pīškiers.

## Testēšona bez lītuotnis

Kod cikls nastruoduoj, nikas naizpylda rindā īlyktūs efektus. Tests, kurs maina modeli tīši, pyrms puorbaudis izsauc
[`settle()`](../../reference/navigator/testing.md#settle).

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
