<!-- source: 6222934c4d1d -->
# Hvarfgjörn gildi

Hvarfgjörn (reactive) eigind lítur út eins og venjuleg eigind en man hver las hana. Breyttu henni, og allt sem er leitt
af henni er úrelt; viðmótshlutarnir sem teiknuðu hana endurteikna. Allt þetta býr í
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Yfirlýsing | Hvað hún er |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | uppspretta: gildi sem þú gefur |
| [`computed`](../../reference/navkit/reactive.md#computed) | gildi leitt af öðrum, endurreiknað þegar það er lesið eftir að þau breytast |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | hvarfgjörn eigind *eins tilviks* sem fylgir segð |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | hliðarverkun sem er keyrð aftur eftir að inntök hennar breytast |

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

Hvaða hlutur sem er með `__dict__` getur borið þær; á [`Widget`](../../reference/navkit/widget.md#widget) biður
breyting á hvaða hvarfgjarnri eigind sem er um endurteikningu. Gefðu breytanlegt sjálfgefið gildi með `factory=`:
`entries: list = reactive(factory=list)`.

**Skrif eru borin saman við tögunina (annotation).** `count: int = reactive(0)` hafnar `str` með
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (sem er `TypeError`). Tagaðu sem `Any`, eða
alls ekki, til að sleppa athuguninni.

## Söfnum verður að skipta út

Breyting er greind þegar eigindinni er gefið *annað* gildi. Að breyta lista á staðnum og gefa eigindinni hann aftur
breytir engu.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Reiknað gildi má ekki skrifa

Reiknað gildi (computed) er hreint: það getur verið keyrt aftur hvenær sem er, jafnvel í miðri teikningu. Að gefa
hvarfgjarnri eigind gildi úr því kastar [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Notaðu
áhrifafall til þess.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindingar

`obj.attr = bind(lambda obj: ...)` lætur eigind eins tilviks fylgja segð. Segðin fær hlutinn sem á eigindina; hún
keyrir latlega og keyrir aftur aðeins þegar eitthvað sem hún las hefur breyst. Í þetta þýðast eiginleikasegðir
ívafsins.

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

- **Að gefa gildi yfir lifandi bindingu kastar villu.** Losaðu bindinguna fyrst með `unbind()`, eða gefðu aðra
  `bind()` til að skipta henni út.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  og [`peek()`](../../reference/navkit/reactive.md#peek) nefna eigindina með klasaeigind hennar (`Widget.width`), ekki
  með streng.
- `bind()` á eigind sem er ekki hvarfgjörn er einfaldlega geymd: ekkert fylgir. Framsetning hennar (repr),
  `<unassigned binding ...>`, kemur upp um það.
- Eiginleika viðmótshluta sem viðmótshlutinn sjálfur stýrir, eins og `path` spjalds, er ekki hægt að binda: honum er
  gefið gildi eftir því sem notandinn færir sig. Gefðu honum upphafsgildi í staðinn.

## Áhrifaföll

Áhrifafall (effect) keyrir einu sinni strax (þannig lærir það hvað það les), svo aftur eftir að eitthvert þessara
gilda breytist. Það keyrir **eftir runu atburðanna, á undan teikningunni**, aldrei í miðjum meðhöndlara. Það má gefa
gildi, lesa diskinn í gegnum þráð, eða hvað sem er annað.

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

**Áhrifaföll eiga heima í `mounted()`** fyrir hvern þann viðmótshluta sem má fjarlægja og setja aftur:
[`remove()`](../../reference/navkit/widget.md#widgetremove) fargar áhrifaföllum alls undirtrésins, og viðmótshluti sem
er settur aftur er tengdur á ný. `effect()` skilar handfangi sem stöðvar það fyrr með `dispose()`.

Notaðu [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) til að lesa gildi inni í áhrifafalli án þess
að vera háð því, venjulega eigindina sem áhrifafallið er í þann mund að gefa gildi.

## Prófanir án forrits

Þegar engin lykkja er í gangi keyrir ekkert áhrifaföllin sem bíða í biðröð. Prófun sem breytir líkani beint kallar á
[`settle()`](../../reference/navigator/testing.md#settle) áður en hún staðhæfir.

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
