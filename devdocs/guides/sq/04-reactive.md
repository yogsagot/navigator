<!-- source: 6222934c4d1d -->
# Vlerat reaktive

Një atribut reaktiv duket si një atribut i zakonshëm, por mban mend kush e lexoi. Ndryshojeni, dhe gjithçka që
rrjedh prej tij del e vjetëruar; widget-et që e vizatuan rivizatohen. Të gjitha këto ndodhen në
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarata | Çfarë është |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | një burim: një vlerë që e caktoni ju |
| [`computed`](../../reference/navkit/reactive.md#computed) | një vlerë e nxjerrë nga të tjerat, e rillogaritur kur lexohet pasi ato ndryshojnë |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | një atribut reaktiv i *një instance të vetme* që ndjek një shprehje |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | një efekt anësor që riekzekutohet pasi ndryshojnë hyrjet e tij |

## `reactive` dhe `computed`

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

Çdo objekt me `__dict__` mund t'i mbajë; te një [`Widget`](../../reference/navkit/widget.md#widget), një ndryshim i
çdo atributi reaktiv kërkon një rivizatim. Një vlerë parazgjedhëse të ndryshueshme jepeni me `factory=`:
`entries: list = reactive(factory=list)`.

**Një shkrim kontrollohet kundrejt anotimit.** `count: int = reactive(0)` refuzon një `str` me
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (një `TypeError`). Anotojeni si `Any`, ose
mos e anotoni fare, për ta anashkaluar kontrollin.

## Koleksionet duhet të zëvendësohen

Një ndryshim vihet re kur atributit i caktohet një vlerë *tjetër*. Ndryshimi i një liste në vend dhe caktimi i saj
përsëri nuk ndryshon asgjë.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Një vlerë e llogaritur nuk mund të shkruajë

Një vlerë e llogaritur (computed) është e pastër: mund të riekzekutohet në çdo çast, madje edhe në mes të një
vizatimi. Caktimi i një atributi reaktiv brenda saj ngre [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Për këtë përdorni një efekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Lidhjet

`obj.attr = bind(lambda obj: ...)` bën që atributi i një instance të vetme të ndjekë një shprehje. Shprehja merr
objektin që e zotëron atributin; ajo ekzekutohet me vonesë (lazily) dhe riekzekutohet vetëm kur ka ndryshuar diçka
që ajo lexoi. Kjo është ajo në të cilën kompilohen shprehjet e vetive të shënjimit.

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

- **Caktimi i një vlere mbi një lidhje aktive ngre një përjashtim.** Së pari `unbind()`, ose caktoni një `bind()`
  tjetër për ta zëvendësuar.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  dhe [`peek()`](../../reference/navkit/reactive.md#peek) e emërtojnë atributin me atributin e tij të klasës
  (`Widget.width`), jo me një varg.
- `bind()` mbi një atribut që nuk është reaktiv thjesht ruhet: asgjë nuk e ndjek. Repr-i i tij,
  `<unassigned binding ...>`, e tradhton këtë.
- Një veti widget-i nëpër të cilën lëviz vetë widget-i, si `path` i një paneli, nuk mund të lidhet: ajo caktohet
  ndërsa përdoruesi lëviz. Jepini asaj një vlerë fillestare në vend të kësaj.

## Efektet

Një efekt ekzekutohet një herë menjëherë (kështu mëson se çfarë lexon), pastaj përsëri pasi ndryshon ndonjë nga ato
vlera. Ai ekzekutohet **pas paketës së ngjarjeve, para vizatimit**, kurrë në mes të një trajtuesi. Mund të caktojë
vlera, të lexojë diskun përmes një fijeje, ose çfarëdo gjëje tjetër.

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

**Efektet i përkasin `mounted()`** për çdo widget që mund të hiqet dhe të vihet përsëri:
[`remove()`](../../reference/navkit/widget.md#widgetremove) asgjëson efektet e gjithë nënpemës, dhe një widget i vënë
përsëri montohet sërish. `effect()` kthen një dorezë, `dispose()` e së cilës e ndalon më herët.

Përdorni [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) për të lexuar një vlerë brenda një efekti
pa u varur prej saj, zakonisht atributin që efekti po bëhet gati ta caktojë.

## Testimi pa aplikacion

Kur nuk po ekzekutohet asnjë cikël, asgjë nuk i zbraz efektet në radhë. Një test që ndryshon një model drejtpërdrejt
thërret [`settle()`](../../reference/navigator/testing.md#settle) para pohimeve.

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
