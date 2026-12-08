<!-- source: 6222934c4d1d -->
# Nirxên reaktîf

Atrîbuteke reaktîf mîna atrîbuteke sade xuya dike, lê bîr dike ka kê ew xwendiye. Wê biguherîne, û her tiştê ku jê hatiye derxistin kevn dibe; widgetên ku ew xêz kirine dîsa xêz dikin. Hemû di [`navkit.reactive`](../../reference/navkit/reactive.md) de ye.

| Danezan | Çi ye |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | çavkaniyek: nirxek ku tu lê datînî |
| [`computed`](../../reference/navkit/reactive.md#computed) | nirxek ku ji yên din tê derxistin, gava piştî guhertina wan tê xwendin dîsa tê hesabkirin |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | atrîbuteke reaktîf a *mînakeke yekane* ku li pey îfadeyekê diçe |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | bandoreke alî ku piştî guhertina têketinên wê dîsa dixebite |

## `reactive` û `computed`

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

Her objeyeke ku `__dict__` heye dikare wan hilgire; li ser [`Widget`](../../reference/navkit/widget.md#widget)ekê, guhertina her atrîbuteke reaktîf dîsa xêzkirinê dixwaze. Nirxeke standard a guherbar bi `factory=` bide: `entries: list = reactive(factory=list)`.

**Nivîsandinek li hember annotationê tê kontrolkirin.** `count: int = reactive(0)` `str`ekê bi [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`ek) red dike. Ji bo ku kontrol were derbaskirin, wekî `Any` annotate bike, an qet neke.

## Berhevok divê bi yên nû werin guhertin

Guhertinek tê dîtin dema ku nirxeke *cuda* li atrîbutê tê danîn. Guhertina lîsteyekê di cih de û dîsa danîna wê tiştekî naguherîne.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Nirxeke hesabkirî nikare binivîse

Nirxeke hesabkirî (computed) pak e: dikare di her kêliyê de dîsa were xebitandin, tewra di nîvê xêzkirinekê de. Danîna nirxekê li atrîbuteke reaktîf ji yekê [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) davêje. Ji bo wê bandorekê (effect) bi kar bîne.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Girêdan

`obj.attr = bind(lambda obj: ...)` atrîbuta mînakekê li pey îfadeyekê dibe. Îfade objeya ku xwediyê atrîbutê ye distîne; ew bi tembelî dixebite û tenê dema ku tiştekî ku wê xwendiye guherî dîsa dixebite. Îfadeyên taybetmendiyan ên nîşankirinê vediguherin vê.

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

- **Danîna nirxekê li ser girêdaneke zindî îstîsnayekê davêje.** Pêşî `unbind()`, an `bind()`eke din deyne da ku wê biguherîne.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) û [`peek()`](../../reference/navkit/reactive.md#peek) navê atrîbutê bi atrîbuta wê ya classê (`Widget.width`) dibin, ne bi rêzenivîsekê.
- `bind()` li ser atrîbuteke ku ne reaktîf e bi tenê tê hilanîn: tiştek li pey naçe. Repr-a wê, `<unassigned binding ...>`, vê eşkere dike.
- Taybetmendiyeke widgetê ku widget bi xwe di nav de digere, wekî `path`a panelekê, nikare were girêdan: ew dema ku bikarhêner diçe tê danîn. Li şûnê nirxeke destpêkê bide wê.

## Bandor

Bandorek (effect) yekser carekê dixebite (bi vî awayî fêr dibe ka çi dixwîne), paşê dîsa piştî ku yek ji wan nirxan diguhere. Ew **piştî koma bûyeran, berî xêzkirinê** dixebite, qet ne di nîvê handlerekê de. Dikare nirxan deyne, dîskê bi threadekê bixwîne, an her tiştekî din bike.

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

**Bandor aîdî `mounted()` ne** ji bo her widgetekê ku dikare were rakirin û dîsa were danîn: [`remove()`](../../reference/navkit/widget.md#widgetremove) bandorên tevahiya bindarê ji holê radike, û widgetek ku dîsa tê danîn dîsa tê mount kirin. `effect()` destekekê vedigerîne ku `dispose()`a wê wê zûtir radiwestîne.

[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) bi kar bîne da ku nirxekê di hundirê bandorekê de bêyî girêdayîbûna bi wê bixwînî, bi gelemperî atrîbuta ku bandor dê nirxê lê deyne.

## Ceribandin bêyî sepanê

Gava xelek naxebite, tiştek bandorên di rêzê de naxebitîne. Testek ku modelekê rasterast diguherîne berî piştrastkirinê [`settle()`](../../reference/navigator/testing.md#settle) gazî dike.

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
