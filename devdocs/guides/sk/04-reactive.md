<!-- source: 6222934c4d1d -->
# Reaktívne hodnoty

Reaktívny atribút vyzerá ako obyčajný atribút, ale pamätá si, kto ho čítal. Zmeňte ho a všetko, čo je z neho
odvodené, prestane byť aktuálne; widgety, ktoré ho vykreslili, sa prekreslia. Všetko to žije v
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarácia | Čo to je |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | zdroj: hodnota, ktorú priraďujete |
| [`computed`](../../reference/navkit/reactive.md#computed) | hodnota odvodená od iných, prepočítaná pri čítaní po ich zmene |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | reaktívny atribút *jednej inštancie*, ktorý sleduje výraz |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | vedľajší efekt, ktorý sa znova spustí po zmene svojich vstupov |

## `reactive` a `computed`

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

Môže ich niesť akýkoľvek objekt s `__dict__`; na [`Widget`](../../reference/navkit/widget.md#widget) si zmena
ktoréhokoľvek reaktívneho atribútu vyžiada prekreslenie. Meniteľnú predvolenú hodnotu zadajte cez `factory=`:
`entries: list = reactive(factory=list)`.

**Zápis sa kontroluje voči anotácii.** `count: int = reactive(0)` odmietne `str` výnimkou
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (je to `TypeError`). Ak chcete kontrolu
vynechať, anotujte ako `Any` alebo vôbec.

## Kolekcie treba nahradiť

Zmena sa zaznamená, keď sa atribútu priradí *iná* hodnota. Zmena zoznamu na mieste a jeho spätné priradenie nezmení
nič.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Vypočítaná hodnota nesmie zapisovať

Vypočítaná hodnota (computed) je čistá: môže sa znova spustiť kedykoľvek, dokonca uprostred vykresľovania.
Priradenie do reaktívneho atribútu z nej vyvolá výnimku [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Na to použite efekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Väzby

`obj.attr = bind(lambda obj: ...)` spôsobí, že atribút jednej inštancie sleduje výraz. Výraz dostane objekt, ktorý
atribút vlastní; vyhodnocuje sa lenivo a znova sa spustí, iba keď sa zmenilo niečo, čo čítal. Práve na toto sa
prekladajú výrazy vlastností v značkovaní.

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

- **Priradenie hodnoty cez živú väzbu vyvolá výnimku.** Najprv zavolajte `unbind()`, alebo priraďte iné `bind()`,
  ktoré ju nahradí.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  a [`peek()`](../../reference/navkit/reactive.md#peek) označujú atribút jeho atribútom triedy (`Widget.width`), nie
  reťazcom.
- `bind()` na atribút, ktorý nie je reaktívny, sa jednoducho uloží: nič ho nesleduje. Prezradí to jeho repr,
  `<unassigned binding ...>`.
- Vlastnosť widgetu, ktorú widget sám mení pri navigácii, napríklad `path` panela, nemožno naviazať: priraďuje sa,
  ako sa používateľ pohybuje. Namiesto toho jej dajte počiatočnú hodnotu.

## Efekty

Efekt sa spustí raz hneď (tak sa dozvie, čo číta) a potom znova po zmene ktorejkoľvek z týchto hodnôt. Beží **po
dávke udalostí, pred vykreslením**, nikdy uprostred obsluhy. Môže priraďovať, čítať disk cez vlákno alebo čokoľvek
iné.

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

**Efekty patria do `mounted()`** pre každý widget, ktorý možno odstrániť a vrátiť späť:
[`remove()`](../../reference/navkit/widget.md#widgetremove) zlikviduje efekty celého podstromu a vrátený widget sa
pripojí znova. `effect()` vracia handle, ktorého `dispose()` ho zastaví skôr.

Pomocou [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) prečítate hodnotu vnútri efektu bez
toho, aby od nej efekt závisel, typicky atribút, ktorý sa efekt chystá priradiť.

## Testovanie bez aplikácie

Keď nebeží slučka, nič nespúšťa efekty zaradené do fronty. Test, ktorý mení model priamo, zavolá pred overením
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
