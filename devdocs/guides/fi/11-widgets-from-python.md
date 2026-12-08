<!-- source: 5d5c54aadec6 -->
# Widgetit Pythonista

Kaiken, minkä merkintäkieli tekee, voi tehdä Pythonissa: merkintäkieli vain generoi Pythonia. Tällä sivulla widgetejä
rakennetaan, muutetaan, sidotaan, etsitään, kohdistetaan ja poistetaan koodissa, ja lopuksi käydään läpi säännöt,
joihin on helppo kompastua.

## Rakentaminen

Jokainen [`Widget`](../../reference/navkit/widget.md#widget) ottaa geometriansa ja `parent`-arvon
avainsana-argumentteina. Komponentti ottaa lisäksi jokaisen esittelemänsä ominaisuuden:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Jokainen lapsi, jonka komponentin merkintä rakentaa, on olemassa jo konstruktorin jälkeen: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Lisääminen ja sijoittelu

`parent.add(child)` (tai `parent=` konstruktorissa) liittää widgetin. Kun se lisätään widgetiin, joka on jo näytöllä,
se asetellaan ja liitetään (mount) heti.

Tavallinen `Widget`-vanhempi asettelee lapsensa omaan kokoonsa, ellei jokin sivu ole **sidottu**. Kun haluat sijoittaa
lapsen itse, sido se:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Merkintäkomponentin (`Dialog`, `Window`) lapset säilyttävät sen, mitä niille annetaan: komponentti ei koskaan asettele
lapsiaan.

## Oma widget, ajettuna ilman näyttöä

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Jokainen `on_*`-käsittelijä on `async def`; synkroninen hylätään, kun luokka luodaan.
- Käsittelijä palauttaa True, kun se käsitteli tapahtuman.
- Reaktiivinen attribuutti, johon kirjoitetaan missä tahansa, piirtää uudelleen kaiken, mikä sitä luki.

## Ominaisuuksien muuttaminen

Sijoita arvo reaktiiviseen attribuuttiin, niin kaikki, mikä sitä lukee, seuraa perässä. Kaksi asiaa hylätään tai jää
huomaamatta:

- **Sijoitus elävän sidonnan päälle nostaa poikkeuksen.** Pura sidonta ensin `unbind()`-kutsulla.
- **Kokoelma on korvattava, ei muutettava**, jotta se lasketaan muuttuneeksi: `w.items = [*w.items, "new"]`, ei
  koskaan `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` nimeää attribuutin sen esittelyn kautta (`Widget.width`, `Label.text`), ei merkkijonona.

**Väistyvä** (yielding) sidonta on oletusarvo, jonka tavallinen sijoitus korvaa hylkäämisen sijaan. Merkintäkielen
käännetyt otsikot sidotaan näin, minkä vuoksi `dialog.ok.text = "~S~ave"` toimii arvon `text: "O~K~"` päällä:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Widgetin ulkoasu määritellään `inline_style`-ominaisuudella tai `merge_style()`-metodilla; sen `style` on laskettu
arvo, eikä siihen voi sijoittaa.

## Efektit kuuluvat metodiin `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) suorittaa funktion heti ja uudelleen aina, kun jokin sen lukema
muuttuu. Widgetin poistaminen hävittää sen efektit, joten widget, joka voidaan poistaa ja panna takaisin (jokainen
valintaikkuna, jokainen ikkuna), esittelee ne metodissa [`mounted()`](../../reference/navkit/widget.md#widgetmounted),
joka suoritetaan jokaisella liittämiskerralla. Vapauta kaikki reaktiivisen graafin ulkopuolinen (ajastin, prosessi)
metodissa [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Käynnissä olevan silmukan ulkopuolella kutsu `navigator.testing`-moduulin `settle()`-funktiota muutoksen ja efektin
tuloksen lukemisen välissä.

## Widgetien etsiminen

Kyselykieltä ei ole; puu koostuu tavallisista attribuuteista.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Mitä haet | Käytä |
|---|---|
| merkinnän lapsi | sen `id` attribuuttina: `dialog.ok`, `field.entry` |
| puu | `widget.children`, `widget.parent` |
| sovellus | `widget.application` (None, kunnes widget on liitetty) |
| se, jolla on näppäimistö | `app.focused` |
| päällimmäinen valintaikkuna tai valikko | `app.modal` |
| ikkunat | `desktop.windows()`, `desktop.active_window` |
| valintaikkunan ohjausobjektit | `dialog.controls()` |

`Widget.name` on se, mihin tyylitiedoston `#name`-valitsin täsmää; se ei ole id.

## Kohdistus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) antaa widgetille näppäimistön ja vastaa, onnistuiko se:
widgetillä on oltava `can_focus`, sen on oltava näkyvissä, käytössä ja liitettynä sekä päällimmäisen valintaikkunan
sisällä, jos sellainen on. `app.focus_next()` ja `app.focus_next(reverse=True)` ovat Tab ja Shift+Tab.

**Siirrä kohdistus samassa kutsussa, joka muuttaa näytettävää**, ei koskaan efektistä, joka suoritetaan vasta koko
tapahtumaerän jälkeen:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Valintaikkuna tai ikkuna kertoo `first_focus`-arvolla, mikä ohjausobjekti saa näppäimistön ensimmäisenä, merkinnässä
tai avainsana-argumenttina.

## Poistaminen

`parent.remove(child)` irrottaa (unmount) lapsen ja kaiken sen alla olevan, suorittaa niiden `unmounting()`-metodit,
hävittää niiden efektit ja pudottaa kohdistuksen, jos se oli niiden sisällä. Widgetin voi myöhemmin lisätä uudelleen.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Ikkunoiden ja valintaikkunoiden sulkeminen

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Älä koskaan poista valintaikkunaa tai ikkunaa vanhemmastaan käsin: `close()` myös vastaa sille, joka sitä odottaa, ja
aktivoi seuraavan ikkunan.

## Valintaikkunoiden käynnistäminen käsittelijöistä

Käsittelijä, joka odottaa valintaikkunaa, jäädyttää ohjelman: se varaa silmukan, jonka pitäisi piirtää valintaikkuna ja
toimittaa sille näppäimet. Käynnistä työ `spawn`-kutsulla ja palaa:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` tarvitsee käynnissä olevan sovelluksen; se nostaa poikkeuksen, jos widget ei ole liitetty sellaiseen.
