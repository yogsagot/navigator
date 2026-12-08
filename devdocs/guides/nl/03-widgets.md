<!-- source: 80b88576cd08 -->
# Widgets

Een [`Widget`](../../reference/navkit/widget.md#widget) is een rechthoek in een boom. Hij tekent zijn eigen cellen,
kan het toetsenbord nemen, en ontvangt de muisevents die op hem gericht zijn. Alles op het scherm, van het kader van
een paneelregel tot het hele bureaublad, is er een.

## Geometrie

`x`, `y`, `width` en `height` zijn reactief en **relatief ten opzichte van de ouder**. De hoofdwidget staat in de
oorsprong van het scherm.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

De applicatie roept bij elke wijziging van grootte
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) aan op de hoofdwidget. Standaard neemt een
widget het hele gebied in en geeft het door aan zijn kinderen, waarbij hij elke zijde ontziet die een binding
draagt. Daarom **bindt een widget die vanuit Python wordt geplaatst zijn zijden** in plaats van ze toe te wijzen,
anders maakt de eerste lay-out hem even groot als zijn ouder:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) en
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) zijn afkortingen voor [bindingen](04-reactive.md);
elke andere vorm is een eigen `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

In opmaak wordt geometrie geschreven als eigenschappen en `anchors:`, en die is allemaal gebonden.

## Tekenen

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) tekent de widget, maar niet zijn kinderen. De
[`Surface`](../../reference/navkit/screen.md#surface) beslaat precies de widget, dus teken vanaf `0, 0`; niets
daarbuiten is bereikbaar.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) vult een rechthoek.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) tekent één string
  en geeft het aantal gebruikte cellen terug.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) tekent één string in
  meerdere stijlen, gegeven als paren `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) tekent een
  kader.

**Teken tekst met `draw_text`/`draw_runs`, nooit cel voor cel.** Zij zetten Hebreeuws en Arabisch, brede tekens en
combinerende tekens goed neer, en spiegelen op een scherm van rechts naar links. Een opschrift met een gemarkeerde
letter is één aanroep van `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Kleuren komen uit de stylesheet: `self.style` voor de widget, `self.part_style("row", selected=True)` voor een
benoemd deel dat hij tekent (zie [Stylesheets](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) tekent over de kinderen heen, voor decoratie
die bovenop moet liggen.

## De boom

[`add(child)`](../../reference/navkit/widget.md#widgetadd) voegt het kind achteraan toe en geeft het terug; het
laatste kind ligt bovenop. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) maakt het los, samen met
alles eronder. `parent` en `children` zijn wat ze zeggen.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Een kind kan zijn ouder ook in de constructor krijgen: `Label(parent=dialog)`.

## Levenscyclus: `mounted()` en `unmounting()`

Een widget is *gekoppeld* (mounted) zolang hij in de boom van een applicatie zit
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) wordt aangeroepen zodra hij erbij komt (ouders eerst);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) vlak voordat hij vertrekt (kinderen eerst). Beide
zijn gewone synchrone methoden.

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

Effecten worden ook in `mounted()` aangemaakt; `remove()` ruimt ze op (zie [Reactieve waarden](04-reactive.md)).

## Focus

Toetsen gaan naar [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Een widget die
ze wil hebben, zet `can_focus = True` en neemt het toetsenbord met
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) gaat verder langs de tabvolgorde (zichtbare
widgets die de focus kunnen krijgen, in boomvolgorde).

Een toets gaat eerst naar de widget met de focus, daarna naar elk van zijn voorouders, tot een handler `True`
teruggeeft. Als niets de focus heeft, bereikt hij alleen de hoofdwidget.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Zet `can_focus` in `__init__` of in opmaak, nooit als gewoon klasse-attribuut: dat zou het reactieve attribuut
overschaduwen.

## Toetsen en de muis

`on_key` krijgt een [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` is de hele toets
(`"ctrl+shift+f6"`), `matches()` vergelijkt met specificaties, `char` is de getypte tekst, `is_printable` zegt of hij
ingevoegd moet worden.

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

`on_mouse_click` krijgt een [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) in **de eigen
coördinaten van de widget**. Dit is elke muismelding, inclusief bewegingen en het wieltje, dus controleer `action`
en `button`. Een dubbelklik komt na de bijbehorende druk binnen als `DoubleClickEvent` (`on_double_click`); plakken
als `PasteEvent` (`on_paste`), dat net als een toets langs het focuspad wordt aangeboden.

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

Toetsen die aan opdrachten gebonden zijn, zijn een beter middel dan een lange `on_key`; zie
[Events, opdrachten en toetsen](05-events-commands-keys.md).

## Modale widgets en overlays

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) voegt een widget toe als laatste
kind van de hoofdwidget, bovenop alles. Een widget met `modal = True` neemt alle invoer zolang hij gekoppeld is: de
focus blijft erbinnen, klikken erbuiten bereiken niets, en de eigen toetsentabel van de applicatie gaat opzij. Als
hij wordt verwijderd, gaat de focus terug.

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

Dialoogvensters, vensters en menu's zijn hierop gebouwd; `Dialog.execute()` van navml legt zichzelf als overlay neer
en antwoordt wanneer het sluit ([Dialoogvensters en besturingselementen](09-dialogs-and-controls.md)). De geometrie
van een dialoogvenster moet gebonden zijn, om dezelfde reden als die van de popup hier.

## De cursor

De cursor van de terminal wordt alleen getoond waar een widget op het focuspad erom vraagt.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) geeft `(x, y)` terug in de eigen
coördinaten van de widget, of `None`. Zijn vorm is de stijleigenschap
[`caret`](../../reference/navkit/widget.md#widgetcaret).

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
