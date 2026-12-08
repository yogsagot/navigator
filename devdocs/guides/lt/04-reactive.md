<!-- source: 6222934c4d1d -->
# Reaktyviosios reikšmės

Reaktyvusis atributas atrodo kaip paprastas atributas, bet įsimena, kas jį skaitė. Pakeiskite jį, ir viskas, kas iš
jo išvesta, pasensta; valdikliai, kurie jį nupiešė, persipiešia. Visa tai yra
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklaracija | Kas tai |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | šaltinis: reikšmė, kurią priskiriate |
| [`computed`](../../reference/navkit/reactive.md#computed) | iš kitų išvesta reikšmė, perskaičiuojama ją skaitant po to, kai jos pasikeičia |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *vieno egzemplioriaus* reaktyvusis atributas, sekantis išraišką |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | šalutinis poveikis, vykdomas iš naujo pasikeitus jo įvestims |

## `reactive` ir `computed`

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

Juos gali turėti bet kuris objektas su `__dict__`; [`Widget`](../../reference/navkit/widget.md#widget) atveju bet
kurio reaktyviojo atributo pakeitimas prašo perpiešimo. Kintamą numatytąją reikšmę nurodykite su `factory=`:
`entries: list = reactive(factory=list)`.

**Įrašoma reikšmė tikrinama pagal anotaciją.** `count: int = reactive(0)` atmeta `str` su
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (tai `TypeError`). Kad tikrinimo nebūtų,
anotuokite `Any` arba visai neanotuokite.

## Kolekcijos turi būti pakeičiamos

Pakeitimas pastebimas, kai atributui priskiriama *kita* reikšmė. Sąrašo keitimas vietoje ir jo priskyrimas atgal
nieko nepakeičia.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Apskaičiuojamoji reikšmė negali rašyti

Apskaičiuojamoji reikšmė yra gryna: ji gali būti perskaičiuota bet kuriuo momentu, net piešimo viduryje. Reaktyviojo
atributo priskyrimas iš jos iškelia [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Tam
naudokite efektą.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Susiejimai

`obj.attr = bind(lambda obj: ...)` priverčia vieno egzemplioriaus atributą sekti išraišką. Išraiška gauna objektą,
kuriam priklauso atributas; ji vykdoma tingiai ir iš naujo tik tada, kai pasikeitė kas nors, ką ji skaitė. Būtent į
tai kompiliuojamos žymėjimo savybių išraiškos.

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

- **Reikšmės priskyrimas veikiančiam susiejimui iškelia išimtį.** Pirma `unbind()` arba priskirkite kitą `bind()`,
  kad jį pakeistumėte.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ir [`peek()`](../../reference/navkit/reactive.md#peek) atributą nurodo jo klasės atributu (`Widget.width`), o ne
  eilute.
- `bind()` atributui, kuris nėra reaktyvusis, tiesiog išsaugomas: niekas jo neseka. Tai išduoda jo repr,
  `<unassigned binding ...>`.
- Valdiklio savybės, kurią valdiklis pats keičia naršydamas, pavyzdžiui, skydelio `path`, susieti negalima: jai
  priskiriama reikšmė naudotojui judant. Vietoj to suteikite jai pradinę reikšmę.

## Efektai

Efektas iš karto paleidžiamas vieną kartą (taip jis sužino, ką skaito), o paskui vėl, kai bet kuri iš tų reikšmių
pasikeičia. Jis vykdomas **po įvykių paketo, prieš piešimą**, niekada apdorojimo funkcijos viduryje. Jis gali
priskirti reikšmes, skaityti diską per giją ar daryti bet ką kita.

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

**Efektai priklauso `mounted()`** bet kuriam valdikliui, kurį galima pašalinti ir vėl įdėti:
[`remove()`](../../reference/navkit/widget.md#widgetremove) sunaikina viso pomedžio efektus, o vėl įdėtas valdiklis
prijungiamas iš naujo. `effect()` grąžina rodyklę, kurios `dispose()` jį sustabdo anksčiau.

Naudokite [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), kad efekto viduje perskaitytumėte
reikšmę nuo jos nepriklausydami, paprastai -- atributą, kurį efektas ketina priskirti.

## Testavimas be programos

Kai ciklas neveikia, niekas neišvykdo eilėje laukiančių efektų. Testas, kuris tiesiogiai keičia modelį, prieš
tikrindamas iškviečia [`settle()`](../../reference/navigator/testing.md#settle).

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
