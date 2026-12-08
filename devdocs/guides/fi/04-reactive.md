<!-- source: 6222934c4d1d -->
# Reaktiiviset arvot

Reaktiivinen attribuutti näyttää tavalliselta attribuutilta, mutta se muistaa, kuka sen luki. Muuta sitä, ja kaikki
siitä johdettu vanhenee; widgetit, jotka piirsivät sen, piirretään uudelleen. Kaikki tämä on moduulissa
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Määrittely | Mikä se on |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | lähde: arvo, jonka asetat |
| [`computed`](../../reference/navkit/reactive.md#computed) | muista johdettu arvo, joka lasketaan uudelleen, kun sitä luetaan niiden muututtua |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *yhden instanssin* reaktiivinen attribuutti, joka seuraa lauseketta |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | sivuvaikutus, joka ajetaan uudelleen syötteidensä muututtua |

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

Niitä voi olla missä tahansa oliossa, jolla on `__dict__`; [`Widget`](../../reference/navkit/widget.md#widget)-oliossa
minkä tahansa reaktiivisen attribuutin muutos pyytää uudelleenpiirtoa. Anna muuttuva oletusarvo `factory=`-argumentilla:
`entries: list = reactive(factory=list)`.

**Kirjoitus tarkistetaan tyyppiannotaatiota vasten.** `count: int = reactive(0)` hylkää `str`-arvon
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)-poikkeuksella (`TypeError`). Annotoi
tyypiksi `Any` tai jätä annotaatio pois, niin tarkistus ohitetaan.

## Kokoelmat täytyy korvata

Muutos huomataan, kun attribuutille asetetaan *eri* arvo. Listan muuttaminen paikallaan ja sen asettaminen takaisin
ei muuta mitään.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Laskettu arvo ei saa kirjoittaa

Laskettu arvo on puhdas: se voidaan ajaa uudelleen milloin tahansa, jopa kesken piirron. Reaktiivisen attribuutin
asettaminen sen sisältä nostaa [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)-poikkeuksen.
Käytä siihen efektiä.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Sidonnat

`obj.attr = bind(lambda obj: ...)` saa yhden instanssin attribuutin seuraamaan lauseketta. Lauseke saa olion, joka
omistaa attribuutin; se ajetaan laiskasti ja uudelleen vain, kun jokin sen lukema on muuttunut. Tähän merkintäkielen
ominaisuuslausekkeet käännetään.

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

- **Arvon asettaminen voimassa olevan sidonnan päälle nostaa poikkeuksen.** Kutsu ensin `unbind()` tai aseta toinen
  `bind()` korvaamaan se.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ja [`peek()`](../../reference/navkit/reactive.md#peek) nimeävät attribuutin sen luokka-attribuutilla
  (`Widget.width`), eivät merkkijonolla.
- `bind()` attribuutille, joka ei ole reaktiivinen, yksinkertaisesti tallennetaan: mikään ei seuraa. Sen repr,
  `<unassigned binding ...>`, paljastaa tämän.
- Widgetin ominaisuutta, jota widget itse siirtää, kuten paneelin `path`-ominaisuutta, ei voi sitoa: se asetetaan
  käyttäjän liikkuessa. Anna sille sen sijaan alkuarvo.

## Efektit

Efekti ajetaan kerran heti (siten se saa selville, mitä se lukee) ja sitten uudelleen, kun jokin noista arvoista
muuttuu. Se ajetaan **tapahtumaerän jälkeen, ennen piirtoa**, ei koskaan kesken käsittelijän. Se saa asettaa
arvoja, lukea levyä säikeen kautta tai mitä tahansa muuta.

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

**Efektit kuuluvat `mounted()`-metodiin** jokaisessa widgetissä, joka voidaan poistaa ja laittaa takaisin:
[`remove()`](../../reference/navkit/widget.md#widgetremove) hävittää koko alipuun efektit, ja takaisin laitettu
widget liitetään uudelleen. `effect()` palauttaa kahvan, jonka `dispose()` pysäyttää sen aiemmin.

Käytä [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek)-funktiota lukeaksesi arvon efektin sisällä
riippumatta siitä, tyypillisesti attribuutin, jonka efekti on asettamassa.

## Testaus ilman sovellusta

Kun silmukka ei ole käynnissä, mikään ei aja jonossa olevia efektejä. Testi, joka muuttaa mallia suoraan, kutsuu
[`settle()`](../../reference/navigator/testing.md#settle)-funktiota ennen väittämiä.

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
