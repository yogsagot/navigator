<!-- source: 6222934c4d1d -->
# Reaktiivsed väärtused

Reaktiivne atribuut näeb välja nagu tavaline atribuut, kuid jätab meelde, kes seda luges. Muutke seda ja kõik sellest
tuletatu on aegunud; vidinad, mis selle joonistasid, joonistatakse uuesti. Kõik see asub moodulis
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaratsioon | Mis see on |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | allikas: väärtus, mille te omistate |
| [`computed`](../../reference/navkit/reactive.md#computed) | teistest tuletatud väärtus, mis arvutatakse ümber, kui seda pärast nende muutumist loetakse |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *ühe isendi* reaktiivne atribuut, mis järgib avaldist |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | kõrvalmõju, mis käivitatakse uuesti pärast selle sisendite muutumist |

## `reactive` ja `computed`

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

Neid võib kanda iga objekt, millel on `__dict__`; [`Widget`](../../reference/navkit/widget.md#widget)-il palub iga
reaktiivse atribuudi muutus uuesti joonistamist. Muudetava vaikeväärtuse andke `factory=`-ga:
`entries: list = reactive(factory=list)`.

**Kirjutamist kontrollitakse annotatsiooni vastu.** `count: int = reactive(0)` lükkab `str`-i tagasi erindiga
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`). Kontrolli vahelejätmiseks
annoteerige `Any`-na või jätke annotatsioon üldse ära.

## Kogumid tuleb asendada

Muutust märgatakse, kui atribuudile omistatakse *teistsugune* väärtus. Loendi muutmine kohapeal ja selle tagasi
omistamine ei muuda midagi.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Arvutatud väärtus ei tohi kirjutada

Arvutatud väärtus (computed) on puhas: seda võidakse käivitada uuesti igal hetkel, isegi joonistamise keskel.
Reaktiivse atribuudi omistamine selle seest tõstatab erindi
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Selleks kasutage efekti.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Sidumised

`obj.attr = bind(lambda obj: ...)` paneb ühe isendi atribuudi avaldist järgima. Avaldis saab objekti, mis atribuuti
omab; see töötab laisalt ja käivitatakse uuesti ainult siis, kui midagi, mida see luges, on muutunud. Just selleks
kompileeritakse märgistuse omaduste avaldised.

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

- **Väärtuse omistamine aktiivse sidumise peale tõstatab erindi.** Kasutage enne `unbind()`-i või omistage selle
  asendamiseks teine `bind()`.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ja [`peek()`](../../reference/navkit/reactive.md#peek) nimetavad atribuudi selle klassiatribuudi kaudu
  (`Widget.width`), mitte stringina.
- `bind()` atribuudil, mis pole reaktiivne, lihtsalt salvestatakse: miski ei järgi. Selle repr,
  `<unassigned binding ...>`, reedab selle.
- Vidina omadust, mida vidin ise muudab liikumise käigus, nagu paneeli `path`, ei saa siduda: see omistatakse
  kasutaja liikumise järgi. Andke sellele selle asemel algväärtus.

## Efektid

Efekt käivitub kohe üks kord (nii saab see teada, mida see loeb) ja seejärel uuesti pärast mõne nende väärtuse
muutumist. See töötab **pärast sündmuste paketti, enne joonistamist**, mitte kunagi käsitleja keskel. See võib
omistada, lugeda ketast lõime kaudu või teha mida tahes muud.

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

**Efektid kuuluvad meetodisse `mounted()`** iga vidina puhul, mida saab eemaldada ja tagasi panna:
[`remove()`](../../reference/navkit/widget.md#widgetremove) hävitab kogu alampuu efektid ja tagasi pandud vidin
paigaldatakse uuesti. `effect()` tagastab pideme, mille `dispose()` peatab selle varem.

Kasutage [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), et lugeda efekti sees väärtust ilma
sellest sõltumata, tavaliselt atribuuti, mida efekt kohe omistama hakkab.

## Testimine ilma rakenduseta

Kui ükski tsükkel ei tööta, ei täida miski järjekorda pandud efekte. Test, mis muudab mudelit otse, kutsub enne
kontrollimist [`settle()`](../../reference/navigator/testing.md#settle).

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
