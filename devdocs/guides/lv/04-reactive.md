<!-- source: 6222934c4d1d -->
# Reaktīvas vērtības

Reaktīvs atribūts izskatās kā parasts atribūts, taču atceras, kas to nolasīja. Mainiet to, un viss, kas no tā
atvasināts, ir novecojis; logrīki, kas to zīmēja, pārzīmējas. Tas viss atrodas
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarācija | Kas tā ir |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | avots: vērtība, ko jūs piešķirat |
| [`computed`](../../reference/navkit/reactive.md#computed) | no citām atvasināta vērtība, kas tiek pārrēķināta, kad to nolasa pēc to maiņas |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *vienas instances* reaktīvs atribūts, kas seko izteiksmei |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | blakusefekts, kas tiek izpildīts no jauna pēc tā ievaddatu maiņas |

## `reactive` un `computed`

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

Tos var nest jebkurš objekts ar `__dict__`; logrīkā [`Widget`](../../reference/navkit/widget.md#widget) jebkura
reaktīvā atribūta maiņa pieprasa pārzīmēšanu. Maināmu noklusējuma vērtību dodiet ar `factory=`:
`entries: list = reactive(factory=list)`.

**Ierakstītā vērtība tiek pārbaudīta pret anotāciju.** `count: int = reactive(0)` noraida `str` ar
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (tas ir `TypeError`). Anotējiet kā `Any`
vai neanotējiet nemaz, lai pārbaudi izlaistu.

## Kolekcijas jāaizstāj

Izmaiņa tiek pamanīta, kad atribūtam piešķir *citu* vērtību. Saraksta mainīšana uz vietas un tā piešķiršana atpakaļ
neko nemaina.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Aprēķināta vērtība nedrīkst rakstīt

Aprēķināta vērtība ir tīra: to var izpildīt no jauna jebkurā brīdī, pat zīmēšanas vidū. Reaktīva atribūta
piešķiršana no tās izraisa [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Tam lietojiet efektu.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Piesaistes

`obj.attr = bind(lambda obj: ...)` liek vienas instances atribūtam sekot izteiksmei. Izteiksme saņem objektu, kam
atribūts pieder; tā izpildās slinki un no jauna tikai tad, kad mainījies kaut kas, ko tā nolasīja. Tieši par to
kompilējas iezīmēšanas īpašību izteiksmes.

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

- **Vērtības piešķiršana pāri dzīvai piesaistei izraisa izņēmumu.** Vispirms `unbind()` vai piešķiriet citu `bind()`,
  lai to aizstātu.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  un [`peek()`](../../reference/navkit/reactive.md#peek) nosauc atribūtu ar tā klases atribūtu (`Widget.width`), nevis
  ar virkni.
- `bind()` atribūtam, kas nav reaktīvs, tiek vienkārši saglabāts: nekas neseko. To atklāj tā repr,
  `<unassigned binding ...>`.
- Logrīka īpašību, pa kuru logrīks pats pārvietojas, piemēram, paneļa `path`, nevar piesaistīt: to piešķir, lietotājam
  pārvietojoties. Tā vietā dodiet tai sākuma vērtību.

## Efekti

Efekts uzreiz izpildās vienreiz (tā tas uzzina, ko nolasa), tad atkal pēc tam, kad kāda no šīm vērtībām mainās.
Tas izpildās **pēc notikumu paketes, pirms zīmēšanas**, nekad apstrādātāja vidū. Tas drīkst piešķirt, lasīt disku
pavedienā vai darīt jebko citu.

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

**Efekti pieder metodei `mounted()`** jebkuram logrīkam, ko var noņemt un ielikt atpakaļ:
[`remove()`](../../reference/navkit/widget.md#widgetremove) likvidē visa apakškoka efektus, un atpakaļ ielikts logrīks
tiek piemontēts no jauna. `effect()` atgriež turi, kuras `dispose()` to aptur agrāk.

Lietojiet [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), lai efektā nolasītu vērtību, nekļūstot
no tās atkarīgs, — parasti atribūtu, ko efekts tūlīt piešķirs.

## Testēšana bez lietotnes

Ja cikls nedarbojas, neviens neizpilda ierindotos efektus. Tests, kas maina modeli tieši, pirms pārbaudes izsauc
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
