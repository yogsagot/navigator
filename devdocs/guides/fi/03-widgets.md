<!-- source: 80b88576cd08 -->
# Widgetit

[`Widget`](../../reference/navkit/widget.md#widget) on suorakulmio puussa. Se piirtää omat solunsa, voi ottaa
näppäimistön ja saa itseensä kohdistuvat hiiritapahtumat. Kaikki näytöllä, paneelin rivin kehyksestä koko
työpöytään, on widget.

## Geometria

`x`, `y`, `width` ja `height` ovat reaktiivisia ja **suhteessa vanhempaan**. Juuri on näytön origossa.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Sovellus kutsuu juurelle [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)-metodia jokaisen
koon muutoksen yhteydessä. Oletuksena widget ottaa koko alueen ja antaa sen lapsilleen, väistäen jokaisen sivun,
jolla on sidonta. Siksi **Pythonista sijoitettu widget sitoo sivunsa** sen sijaan, että asettaisi ne, tai
ensimmäinen asettelu tekee siitä vanhempansa kokoisen:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ja
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ovat lyhenteitä [sidonnoille](04-reactive.md);
mikä tahansa muu muoto on oma `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Merkintäkielessä geometria kirjoitetaan ominaisuuksina ja `anchors:`-lohkona, ja kaikki se on sidottua.

## Piirtäminen

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) piirtää widgetin mutta ei sen lapsia.
[`Surface`](../../reference/navkit/screen.md#surface) kattaa tarkalleen widgetin, joten piirrä kohdasta `0, 0`;
sen ulkopuolelle ei ylety.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) täyttää suorakulmion.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) piirtää yhden
  merkkijonon ja palauttaa käytettyjen solujen määrän.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) piirtää yhden merkkijonon
  useilla tyyleillä, jotka annetaan `(text, style)`-pareina.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) piirtää
  kehyksen.

**Piirrä teksti `draw_text`- ja `draw_runs`-metodeilla, ei koskaan solu kerrallaan.** Ne asettelevat hepreaa ja
arabiaa, leveitä merkkejä ja yhdistyviä merkkejä sekä peilaavat oikealta vasemmalle -näytöllä. Kuvateksti, jossa on
korostettu kirjain, on yksi `draw_runs`-kutsu:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Värit tulevat tyylitiedostosta: `self.style` widgetille, `self.part_style("row", selected=True)` nimetylle osalle,
jonka se piirtää (katso [Tyylitiedostot](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) piirtää lasten päälle koristelua varten, jonka
täytyy olla päällimmäisenä.

## Puu

[`add(child)`](../../reference/navkit/widget.md#widgetadd) lisää lapsen viimeiseksi ja palauttaa sen; viimeinen
lapsi on päällimmäisenä. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) irrottaa sen ja kaiken
sen alla olevan. `parent` ja `children` ovat sitä, mitä nimi sanoo.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Lapselle voi myös antaa vanhemman konstruktorissa: `Label(parent=dialog)`.

## Elinkaari: `mounted()` ja `unmounting()`

Widget on *liitetty* (mounted), kun se on sovelluksen puussa
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) kutsutaan, kun se liittyy puuhun (vanhemmat ensin);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) juuri ennen kuin se lähtee (lapset ensin).
Molemmat ovat tavallisia synkronisia metodeja.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Efektit luodaan myös `mounted()`-metodissa; `remove()` hävittää ne (katso [Reaktiiviset arvot](04-reactive.md)).

## Kohdistus

Näppäimet menevät [`Application.focused`](../../reference/navkit/application.md#applicationfocused)-widgetille.
Widget, joka haluaa niitä, asettaa `can_focus = True` ja ottaa näppäimistön
[`focus()`](../../reference/navkit/widget.md#widgetfocus)-metodilla.
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) siirtyy sarkainjärjestyksessä (näkyvät,
kohdistettavat widgetit puun järjestyksessä).

Näppäin menee ensin kohdistetulle widgetille ja sitten kullekin sen esivanhemmalle, kunnes jokin käsittelijä
palauttaa `True`. Kun mikään ei ole kohdistettuna, se tavoittaa vain juuren.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Aseta `can_focus` `__init__`-metodissa tai merkintäkielellä, ei koskaan tavallisena luokka-attribuuttina: se
peittäisi reaktiivisen attribuutin.

## Näppäimet ja hiiri

`on_key` saa [`KeyEvent`](../../reference/navkit/events.md#keyevent)-tapahtuman: `name` on koko näppäin
(`"ctrl+shift+f6"`), `matches()` vertaa määrittelyihin, `char` on kirjoitettu teksti ja `is_printable` kertoo,
lisätäänkö se.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` saa [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)-tapahtuman **widgetin
omissa koordinaateissa**. Se on jokainen hiiren raportti, liikkeet ja rulla mukaan lukien, joten tarkista `action`
ja `button`. Kaksoisnapsautus saapuu `DoubleClickEvent`-tapahtumana (`on_double_click`) painalluksensa jälkeen;
liitos `PasteEvent`-tapahtumana (`on_paste`), jota tarjotaan kohdistuspolulle kuten näppäintä.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Komentoihin sidotut näppäimet ovat parempi työkalu kuin pitkä `on_key`; katso
[Tapahtumat, komennot ja näppäimet](05-events-commands-keys.md).

## Modaaliset widgetit ja peitekerrokset

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) lisää widgetin juuren viimeiseksi
lapseksi kaiken päälle. Widget, jolla on `modal = True`, ottaa kaiken syötteen niin kauan kuin se on liitettynä:
kohdistus pysyy sen sisällä, sen ulkopuolelle osuvat napsautukset eivät tavoita mitään, ja sovelluksen oma
näppäintaulukko väistyy. Sen poistaminen palauttaa kohdistuksen.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Valintaikkunat, ikkunat ja valikot on rakennettu tämän päälle; navml:n `Dialog.execute()` asettaa itsensä
peitekerrokseksi ja vastaa sulkeutuessaan ([Valintaikkunat ja ohjausobjektit](09-dialogs-and-controls.md)).
Valintaikkunan geometria täytyy sitoa samasta syystä kuin tämän esimerkin ponnahdusikkunan.

## Kohdistin

Päätteen kohdistin näytetään vain siellä, missä jokin kohdistuspolun widget sitä pyytää.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) palauttaa `(x, y)` widgetin omissa
koordinaateissa tai `None`. Sen muodon määrää [`caret`](../../reference/navkit/widget.md#widgetcaret)-tyyliominaisuus.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
