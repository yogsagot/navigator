<!-- source: 6222934c4d1d -->
# Thamani tendaji

Atribuuti tendaji inaonekana kama atribuuti ya kawaida lakini hukumbuka nani aliisoma. Ibadilishe, na kila kitu
kinachotokana nayo kinapitwa na wakati; wijeti zilizoichora hujichora upya. Yote haya yamo katika
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Tamko | Ni nini |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | chanzo: thamani unayoigawa |
| [`computed`](../../reference/navkit/reactive.md#computed) | thamani inayotokana na nyingine, hukokotolewa upya inaposomwa baada ya hizo kubadilika |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | atribuuti tendaji ya *mfano (instance) mmoja* inayofuata usemi |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | athari ya kando inayoendeshwa upya baada ya ingizo zake kubadilika |

## `reactive` na `computed`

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

Kitu chochote chenye `__dict__` kinaweza kuzibeba; kwenye [`Widget`](../../reference/navkit/widget.md#widget),
badiliko la atribuuti yoyote tendaji huomba kuchorwa upya. Toa thamani chaguo-msingi inayoweza kubadilika kwa
`factory=`: `entries: list = reactive(factory=list)`.

**Ugawaji hukaguliwa dhidi ya annotation.** `count: int = reactive(0)` hukataa `str` kwa
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`). Andika annotation kama
`Any`, au usiandike kabisa, ili kuruka ukaguzi.

## Mikusanyiko lazima ibadilishwe kwa mpya

Badiliko hutambuliwa pale atribuuti inapogawiwa thamani *tofauti*. Kubadilisha orodha papo hapo na kuigawa tena
hakubadilishi chochote.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Thamani iliyokokotolewa haiwezi kuandika

Thamani iliyokokotolewa (computed) ni safi: inaweza kuendeshwa upya wakati wowote, hata katikati ya uchoraji.
Kugawa atribuuti tendaji kutoka ndani yake hutupa
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Tumia athari (effect) kwa hilo.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Ufungaji

`obj.attr = bind(lambda obj: ...)` hufanya atribuuti ya mfano mmoja ifuate usemi. Usemi hupokea kitu kinachomiliki
atribuuti hiyo; huendeshwa kwa uvivu (lazily) na huendeshwa upya tu pale kitu ulichokisoma kimebadilika. Hiki ndicho
ambacho semi za sifa za markup hukusanywa kuwa.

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

- **Kugawa thamani juu ya ufungaji ulio hai hutupa hitilafu.** Tumia `unbind()` kwanza, au gawa `bind()` nyingine
  kuubadilisha.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  na [`peek()`](../../reference/navkit/reactive.md#peek) hutaja atribuuti kwa atribuuti yake ya darasa
  (`Widget.width`), si kwa mfuatano wa herufi.
- `bind()` kwenye atribuuti isiyo tendaji huhifadhiwa tu: hakuna kinachofuata. repr yake,
  `<unassigned binding ...>`, hufichua hilo.
- Sifa ya wijeti ambayo wijeti yenyewe huiongoza, kama `path` ya paneli, haiwezi kufungwa: hugawiwa kadiri mtumiaji
  anavyosogea. Ipe thamani ya kuanzia badala yake.

## Athari

Athari huendeshwa mara moja papo hapo (ndivyo inavyojua inasoma nini), kisha tena baada ya thamani yoyote kati ya
hizo kubadilika. Huendeshwa **baada ya kundi la matukio, kabla ya uchoraji**, kamwe si katikati ya kishughulikiaji.
Inaweza kugawa thamani, kusoma diski kupitia uzi, au kitu kingine chochote.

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

**Athari ni za `mounted()`** kwa wijeti yoyote inayoweza kuondolewa na kurudishwa:
[`remove()`](../../reference/navkit/widget.md#widgetremove) huondoa athari za mti mdogo wote, na wijeti
iliyorudishwa hupachikwa tena. `effect()` hurudisha kishikio ambacho `dispose()` yake huisimamisha mapema.

Tumia [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) kusoma thamani ndani ya athari bila
kuitegemea, kwa kawaida atribuuti ambayo athari iko karibu kuigawa.

## Kujaribu bila programu

Bila kitanzi kinachoendeshwa, hakuna kinachotekeleza athari zilizo kwenye foleni. Jaribio linalobadilisha modeli
moja kwa moja huita [`settle()`](../../reference/navigator/testing.md#settle) kabla ya kuthibitisha.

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
