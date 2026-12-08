<!-- source: 6222934c4d1d -->
# Reactieve waarden

Een reactief attribuut ziet eruit als een gewoon attribuut, maar onthoudt wie het heeft gelezen. Verander het, en
alles wat ervan is afgeleid is verouderd; de widgets die het hebben getekend, tekenen opnieuw. Het zit allemaal in
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Declaratie | Wat het is |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | een bron: een waarde die u toewijst |
| [`computed`](../../reference/navkit/reactive.md#computed) | een waarde afgeleid van andere, herberekend wanneer ze wordt gelezen nadat die zijn veranderd |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | een reactief attribuut van *één instantie* dat een expressie volgt |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | een neveneffect dat opnieuw draait nadat zijn invoer verandert |

## `reactive` en `computed`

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

Elk object met een `__dict__` kan ze dragen; op een [`Widget`](../../reference/navkit/widget.md#widget) vraagt een
wijziging van elk reactief attribuut om opnieuw tekenen. Geef een veranderlijke standaardwaarde met `factory=`:
`entries: list = reactive(factory=list)`.

**Een toewijzing wordt gecontroleerd tegen de annotatie.** `count: int = reactive(0)` weigert een `str` met
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (een `TypeError`). Annoteer als `Any`, of
helemaal niet, om de controle over te slaan.

## Collecties moeten worden vervangen

Een wijziging wordt opgemerkt wanneer het attribuut een *andere* waarde krijgt. Een lijst ter plekke wijzigen en hem
terug toewijzen verandert niets.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Een berekende waarde mag niet schrijven

Een computed is puur: hij kan op elk moment opnieuw worden uitgevoerd, zelfs midden in het tekenen. Een reactief
attribuut toewijzen vanuit een computed werpt
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) op. Gebruik daarvoor een effect.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bindingen

`obj.attr = bind(lambda obj: ...)` laat het attribuut van één instantie een expressie volgen. De expressie krijgt
het object dat het attribuut bezit; ze wordt lui uitgevoerd en alleen opnieuw wanneer iets wat ze heeft gelezen, is
veranderd. Dit is waar de eigenschapsexpressies van de opmaak naar worden gecompileerd.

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

- **Een waarde toewijzen over een actieve binding werpt een exceptie op.** Eerst `unbind()`, of wijs een andere
  `bind()` toe om haar te vervangen.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  en [`peek()`](../../reference/navkit/reactive.md#peek) noemen het attribuut bij zijn klasse-attribuut
  (`Widget.width`), niet met een string.
- `bind()` op een attribuut dat niet reactief is, wordt gewoon opgeslagen: niets volgt. Zijn repr,
  `<unassigned binding ...>`, verraadt dat.
- Een eigenschap van een widget waarin de widget zelf navigeert, zoals het `path` van een paneel, kan niet gebonden
  worden: ze wordt toegewezen terwijl de gebruiker zich verplaatst. Geef haar in plaats daarvan een beginwaarde.

## Effecten

Een effect draait één keer meteen (zo leert het wat het leest), en daarna opnieuw nadat een van die waarden
verandert. Het draait **na de batch van events, vóór het tekenen**, nooit midden in een handler. Het mag toewijzen,
de schijf via een thread lezen, of wat dan ook.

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

**Effecten horen in `mounted()`** voor elke widget die verwijderd en teruggezet kan worden:
[`remove()`](../../reference/navkit/widget.md#widgetremove) ruimt de effecten van de hele deelboom op, en een widget
die wordt teruggezet, wordt opnieuw gekoppeld. `effect()` geeft een handle terug waarvan `dispose()` het eerder
stopt.

Gebruik [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) om binnen een effect een waarde te lezen
zonder ervan af te hangen, doorgaans het attribuut dat het effect zo meteen gaat toewijzen.

## Testen zonder applicatie

Zonder draaiende loop voert niets de effecten in de wachtrij uit. Een test die een model rechtstreeks wijzigt, roept
[`settle()`](../../reference/navigator/testing.md#settle) aan voordat hij controleert.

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
