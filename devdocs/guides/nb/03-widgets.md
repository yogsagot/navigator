<!-- source: 80b88576cd08 -->
# Widgeter

En [`Widget`](../../reference/navkit/widget.md#widget) er et rektangel i et tre. Den tegner sine egne celler, kan ta
tastaturet, og mottar musehendelsene som er rettet mot den. Alt på skjermen, fra rammen rundt en panelrad til hele
skrivebordet, er en widget.

## Geometri

`x`, `y`, `width` og `height` er reaktive og **relative til forelderen**. Roten står i skjermens origo.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programmet kaller [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) på roten ved hver
størrelsesendring. Som standard tar en widget hele området og gir det videre til barna sine, og hopper over hver
side som har en binding. Derfor **binder en widget som plasseres fra Python, sidene sine** i stedet for å tilordne
dem, ellers gjør det første oppsettet den like stor som forelderen:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) og
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) er snarveier for [bindinger](04-reactive.md); enhver
annen form er en egen `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

I markering skrives geometrien som egenskaper og `anchors:`, og alt sammen er bundet.

## Tegning

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) tegner widgeten, men ikke barna. Flaten,
[`Surface`](../../reference/navkit/screen.md#surface), dekker nøyaktig widgeten, så tegn fra `0, 0`; ingenting
utenfor kan nås.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) fyller et rektangel.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) tegner én streng
  og returnerer antall celler som ble brukt.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) tegner én streng i flere
  stiler, gitt som `(text, style)`-par.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) tegner en ramme.

**Tegn tekst med `draw_text`/`draw_runs`, aldri én celle om gangen.** De legger ut hebraisk og arabisk, brede tegn
og kombinerende tegn, og speilvender på en skjerm som går fra høyre til venstre. En tekst med en uthevet bokstav er
ett `draw_runs`-kall:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Fargene kommer fra stilarket: `self.style` for widgeten, `self.part_style("row", selected=True)` for en navngitt
del den tegner (se [Stilark](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) tegner over barna, for pynt som må ligge
øverst.

## Treet

[`add(child)`](../../reference/navkit/widget.md#widgetadd) legger til barnet sist og returnerer det; det siste barnet
ligger øverst. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) kobler det fra sammen med alt under
det. `parent` og `children` er det navnene sier.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Et barn kan også få forelderen sin i konstruktøren: `Label(parent=dialog)`.

## Livssyklus: `mounted()` og `unmounting()`

En widget er *montert* så lenge den er i et programs tre
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) kalles når den kommer inn (foreldre først);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) rett før den forlater treet (barn først). Begge
er vanlige synkrone metoder.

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

Effekter opprettes også i `mounted()`; `remove()` avvikler dem (se [Reaktive verdier](04-reactive.md)).

## Fokus

Taster går til [`Application.focused`](../../reference/navkit/application.md#applicationfocused). En widget som vil
ha dem, setter `can_focus = True` og tar tastaturet med [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) flytter seg langs tabulatorrekkefølgen
(synlige widgeter som kan få fokus, i treets rekkefølge).

En tast går først til widgeten som har fokus, deretter til hver av dens forfedre, til en behandler returnerer
`True`. Når ingenting har fokus, når den bare roten.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Sett `can_focus` i `__init__` eller med markering, aldri som et vanlig klasseattributt: det ville skygge for det
reaktive.

## Taster og musen

`on_key` får en [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` er hele tasten (`"ctrl+shift+f6"`),
`matches()` sammenligner med spesifikasjoner, `char` er teksten som ble skrevet, `is_printable` sier om den skal
settes inn.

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

`on_mouse_click` får en [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) i **widgetens egne
koordinater**. Det er hver musemelding, bevegelser og hjul medregnet, så sjekk `action` og `button`.
Et dobbeltklikk kommer som en `DoubleClickEvent` (`on_double_click`) etter trykket sitt; en innliming som en
`PasteEvent` (`on_paste`), som tilbys fokusveien på samme måte som en tast.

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

Taster bundet til kommandoer er et bedre verktøy enn en lang `on_key`; se
[Hendelser, kommandoer og taster](05-events-commands-keys.md).

## Modale widgeter og overlegg

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) legger til en widget som rotens
siste barn, over alt annet. En widget med `modal = True` tar all inndata mens den er montert: fokuset blir inne i
den, klikk utenfor når ingenting, og programmets egen tastetabell trer til side. Når den fjernes, gis fokuset
tilbake.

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

Dialogbokser, vinduer og menyer er bygd på dette; navmls `Dialog.execute()` legger seg selv som overlegg og svarer
når den lukkes ([Dialogbokser og kontroller](09-dialogs-and-controls.md)). En dialogboks' geometri må være bundet av
samme grunn som popup-vinduets her.

## Markøren

Terminalens markør vises bare der en widget på fokusveien ber om den.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) returnerer `(x, y)` i widgetens egne
koordinater, eller `None`. Formen bestemmes av stilegenskapen [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
