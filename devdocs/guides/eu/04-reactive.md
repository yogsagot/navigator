<!-- source: 6222934c4d1d -->
# Balio erreaktiboak

Atributu erreaktibo batek atributu arrunt baten itxura du, baina nork irakurri duen gogoratzen du. Aldatu, eta
hartatik eratorritako guztia zaharkituta geratzen da; hura margotu zuten widgetak berriro margotzen dira. Dena
[`navkit.reactive`](../../reference/navkit/reactive.md) moduluan dago.

| Adierazpena | Zer den |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | iturri bat: zuk esleitzen duzun balio bat |
| [`computed`](../../reference/navkit/reactive.md#computed) | besteetatik eratorritako balio bat, haiek aldatu ondoren irakurtzean berkalkulatzen dena |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *instantzia bakar baten* atributu erreaktibo bat, adierazpen bati jarraitzen diona |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | bigarren mailako efektu bat, bere sarrerak aldatu ondoren berriro exekutatzen dena |

## `reactive` eta `computed`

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

`__dict__` duen edozein objektuk eraman ditzake; [`Widget`](../../reference/navkit/widget.md#widget) batean, edozein
atributu erreaktiboren aldaketak berriro margotzea eskatzen du. Eman balio lehenetsi aldakor bat `factory=` bidez:
`entries: list = reactive(factory=list)`.

**Idazketa bat anotazioaren aurka egiaztatzen da.** `count: int = reactive(0)` atributuak `str` bat baztertzen du
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) salbuespenarekin (`TypeError` bat).
Anotatu `Any` gisa, edo ez anotatu batere, egiaztapena saltatzeko.

## Bildumak ordezkatu egin behar dira

Aldaketa bat atributuari balio *desberdin* bat esleitzen zaionean hautematen da. Zerrenda bat bere lekuan aldatu eta
berriro esleitzeak ez du ezer aldatzen.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Balio kalkulatu batek ezin du idatzi

Balio kalkulatu bat purua da: edozein unetan berriro exekuta daiteke, baita margotze baten erdian ere. Hartatik
atributu erreaktibo bati balio bat esleitzeak [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)
jaurtitzen du. Erabili efektu bat horretarako.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Loturak

`obj.attr = bind(lambda obj: ...)` idazteak instantzia bakar baten atributua adierazpen bati jarraiarazten dio.
Adierazpenak atributuaren jabe den objektua jasotzen du; modu alferrean (lazy) exekutatzen da eta irakurri zuen
zerbait aldatu denean soilik berriro exekutatzen da. Hau da markaketaren propietate-adierazpenak konpilatzen direna.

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

- **Lotura bizi baten gainean balio bat esleitzeak salbuespena jaurtitzen du.** Lehenik `unbind()`, edo esleitu
  beste `bind()` bat ordezkatzeko.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  eta [`peek()`](../../reference/navkit/reactive.md#peek) funtzioek atributua bere klase-atributuaren bidez
  izendatzen dute (`Widget.width`), ez kate baten bidez.
- Erreaktiboa ez den atributu baten gaineko `bind()` gorde besterik ez da egiten: ezerk ez dio jarraitzen. Haren
  repr-ak, `<unassigned binding ...>`, salatzen du.
- Widgetak berak nabigatzen duen widget-propietate bat, panel baten `path` adibidez, ezin da lotu: erabiltzailea
  mugitu ahala esleitzen da. Eman hasierako balio bat horren ordez.

## Efektuak

Efektu bat behin exekutatzen da berehala (horrela ikasten du zer irakurtzen duen), eta gero berriro balio horietako
edozein aldatu ondoren. **Gertaera-sortaren ondoren, margotu aurretik** exekutatzen da, inoiz ez kudeatzaile baten
erdian. Balioak esleitu ditzake, diskoa hari baten bidez irakurri, edo beste edozer egin.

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

**Efektuak `mounted()` metodoan sortu behar dira** kendu eta berriro jar daitekeen edozein widgetetan:
[`remove()`](../../reference/navkit/widget.md#widgetremove) metodoak azpizuhaitz osoaren efektuak askatzen ditu, eta
berriro jarritako widget bat berriro muntatzen da. `effect()` funtzioak helduleku bat itzultzen du, eta haren
`dispose()` metodoak lehenago gelditzen du.

Erabili [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) efektu baten barruan balio bat haren
mendekotasunik sortu gabe irakurtzeko, normalean efektua esleitzera doan atributua bera.

## Probak aplikaziorik gabe

Begiztarik exekutatzen ari ez denean, ezerk ez ditu ilaratutako efektuak husten. Eredu bat zuzenean aldatzen duen
proba batek [`settle()`](../../reference/navigator/testing.md#settle) deitzen du baieztatu aurretik.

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
