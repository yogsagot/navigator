<!-- source: 80b88576cd08 -->
# Viðmótshlutar

[`Widget`](../../reference/navkit/widget.md#widget) (viðmótshluti) er rétthyrningur í tré. Hann teiknar sína eigin
reiti, getur tekið við lyklaborðinu og fær músaratburðina sem beinast að honum. Allt á skjánum, frá ramma raðar í
spjaldi til alls skjáborðsins, er viðmótshluti.

## Rúmfræði

`x`, `y`, `width` og `height` eru hvarfgjörn og **miðast við foreldrið**. Rótin situr í upphafspunkti skjásins.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Forritið kallar á [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) á rótinni við hverja
stærðarbreytingu. Sjálfgefið tekur viðmótshluti allt svæðið og afhendir börnum sínum það, og sneiðir hjá hverri hlið
sem ber bindingu. Því **bindur viðmótshluti sem er staðsettur úr Python hliðar sínar** í stað þess að gefa þeim gildi,
annars gerir fyrsta uppröðunin hann jafnstóran foreldrinu:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) og
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) eru styttingar fyrir [bindingar](04-reactive.md);
hvaða önnur lögun sem er er þín eigin `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Í ívafi er rúmfræði skrifuð sem eiginleikar og `anchors:`, og hún er öll bundin.

## Teikning

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) teiknar viðmótshlutann en ekki börn hans.
[`Surface`](../../reference/navkit/screen.md#surface) nær nákvæmlega yfir viðmótshlutann, svo teiknaðu frá `0, 0`;
ekki er hægt að ná til neins utan hans.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) fyllir rétthyrning.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) teiknar einn streng
  og skilar fjölda reitanna sem voru notaðir.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) teiknar einn streng í
  nokkrum stílum, gefnum sem `(text, style)`-pör.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) teiknar ramma.

**Teiknaðu texta með `draw_text`/`draw_runs`, aldrei einn reit í einu.** Þau raða hebresku og arabísku, breiðum
stöfum og samsetningarmerkjum, og spegla á skjá sem les frá hægri til vinstri. Skjátexti með auðkenndum staf er eitt
`draw_runs`-kall:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Litirnir koma úr stílblaðinu: `self.style` fyrir viðmótshlutann, `self.part_style("row", selected=True)` fyrir
nefndan hluta sem hann teiknar (sjá [Stílblöð](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) teiknar yfir börnin, fyrir skraut sem verður
að liggja efst.

## Tréð

[`add(child)`](../../reference/navkit/widget.md#widgetadd) bætir barninu aftast og skilar því; síðasta barnið er efst.
[`remove(child)`](../../reference/navkit/widget.md#widgetremove) losar það og allt sem undir því er. `parent` og
`children` eru það sem þau segja.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Einnig má gefa barni foreldri sitt í smiðnum: `Label(parent=dialog)`.

## Lífsferill: `mounted()` og `unmounting()`

Viðmótshluti er *tengdur* (mounted) meðan hann er í tré forrits
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
Kallað er á [`mounted()`](../../reference/navkit/widget.md#widgetmounted) þegar hann bætist við (foreldrar fyrst);
á [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) rétt áður en hann fer (börn fyrst). Báðar eru
venjulegar samstilltar aðferðir.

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

Áhrifaföll (effects) eru líka búin til í `mounted()`; `remove()` fargar þeim (sjá [Hvarfgjörn gildi](04-reactive.md)).

## Fókus

Lyklar fara til [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Viðmótshluti sem
vill fá þá setur `can_focus = True` og tekur lyklaborðið með [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) færir sig eftir tab-röðinni (sýnilegir
viðmótshlutar sem geta tekið fókus, í röð trésins).

Lykill fer fyrst til viðmótshlutans með fókus, svo til hvers forföður hans, þar til meðhöndlari skilar `True`. Þegar
ekkert hefur fókus nær hann aðeins til rótarinnar.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Settu `can_focus` í `__init__` eða með ívafi, aldrei sem venjulega klasaeigind: hún myndi skyggja á hvarfgjörnu
eigindina.

## Lyklar og músin

`on_key` fær [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` er allur lykillinn (`"ctrl+shift+f6"`),
`matches()` ber saman við lýsingar, `char` er textinn sem var sleginn inn, `is_printable` segir hvort eigi að setja
hann inn.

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

`on_mouse_click` fær [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) í **eigin hnitum
viðmótshlutans**. Það er hver músartilkynning, hreyfingar og hjól meðtalin, svo athugaðu `action` og `button`.
Tvísmellur berst sem `DoubleClickEvent` (`on_double_click`) á eftir niðurþrýstingi sínum; líming sem `PasteEvent`
(`on_paste`), sem er boðin fókusleiðinni eins og lykill.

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

Lyklar bundnir við skipanir eru betra verkfæri en langt `on_key`; sjá
[Atburðir, skipanir og lyklar](05-events-commands-keys.md).

## Einráðir viðmótshlutar og yfirlög

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) bætir viðmótshluta við sem síðasta
barni rótarinnar, ofan á öllu. Einráður (modal) viðmótshluti, með `modal = True`, tekur allt inntak meðan hann er tengdur: fókusinn helst
inni í honum, smellir utan hans ná ekki til neins, og eigin lyklatafla forritsins víkur. Þegar hann er fjarlægður fær
fyrri viðmótshlutinn fókusinn aftur.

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

Svargluggar, gluggar og valmyndir eru byggð á þessu; `Dialog.execute()` í navml leggur sig yfir og svarar þegar hann
lokast ([Svargluggar og stýringar](09-dialogs-and-controls.md)). Rúmfræði svarglugga verður að vera bundin af sömu
ástæðu og rúmfræði sprettigluggans hér.

## Bendillinn

Bendill útstöðvarinnar sést aðeins þar sem viðmótshluti á fókusleiðinni biður um hann.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) skilar `(x, y)` í eigin hnitum
viðmótshlutans, eða `None`. Lögun hans er stíleiginleikinn [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
