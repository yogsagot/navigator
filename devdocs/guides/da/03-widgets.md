<!-- source: 80b88576cd08 -->
# Widgets

En [`Widget`](../../reference/navkit/widget.md#widget) er et rektangel i et træ. Den tegner sine egne celler, kan tage
tastaturet og modtager de musehændelser, der er rettet mod den. Alt på skærmen, fra en panelrækkes ramme til hele
skrivebordet, er en widget.

## Geometri

`x`, `y`, `width` og `height` er reaktive og **relative til forælderen**. Roden sidder i skærmens origo.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programmet kalder [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) på roden ved hver
størrelsesændring. Som standard tager en widget hele området og giver det videre til sine børn og springer enhver
side over, der har en binding. Derfor **binder en widget, der placeres fra Python, sine sider** i stedet for at
tildele dem, ellers gør det første layout den lige så stor som forælderen:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) og
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) er genveje til [bindinger](04-reactive.md); enhver
anden form er en `bind()`, du selv skriver:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

I markup skrives geometrien som egenskaber og `anchors:`, og den er bundet hele vejen igennem.

## Tegning

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) tegner widgetten, men ikke dens børn.
[`Surface`](../../reference/navkit/screen.md#surface) dækker præcis widgetten, så tegn fra `0, 0`; intet uden for den
kan nås.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) udfylder et rektangel.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) tegner én streng og
  returnerer de brugte celler.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) tegner én streng i flere
  stilarter, givet som `(text, style)`-par.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) tegner en ramme.

**Tegn tekst med `draw_text`/`draw_runs`, aldrig én celle ad gangen.** De lægger hebraisk og arabisk ud, håndterer
brede tegn og kombinerende tegn og spejler på en skærm fra højre mod venstre. En billedtekst med et fremhævet bogstav
er ét `draw_runs`-kald:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Farverne kommer fra stylesheetet: `self.style` for widgetten, `self.part_style("row", selected=True)` for en navngiven
del, den tegner (se [Stylesheets](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) tegner oven på børnene, til dekoration, der
skal ligge øverst.

## Træet

[`add(child)`](../../reference/navkit/widget.md#widgetadd) tilføjer barnet sidst og returnerer det; det sidste barn
ligger øverst. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) frakobler det og alt under det.
`parent` og `children` er, hvad de siger.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Et barn kan også få sin forælder i konstruktøren: `Label(parent=dialog)`.

## Livscyklus: `mounted()` og `unmounting()`

En widget er *monteret*, mens den er i et programs træ
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) kaldes, så snart den kommer med (forældre først);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) lige før den forlader træet (børn først). Begge er
almindelige synkrone metoder.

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

Effekter oprettes også i `mounted()`; `remove()` nedlægger dem (se [Reaktive værdier](04-reactive.md)).

## Fokus

Taster går til [`Application.focused`](../../reference/navkit/application.md#applicationfocused). En widget, der vil
have dem, sætter `can_focus = True` og tager tastaturet med [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) flytter langs tabulatorrækkefølgen (synlige
widgets, der kan få fokus, i træets rækkefølge).

En tast går først til den widget, der har fokus, og derefter til hver af dens forfædre, indtil en handler returnerer
`True`. Når intet har fokus, når den kun roden.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Sæt `can_focus` i `__init__` eller med markup, aldrig som en almindelig klasseattribut: den ville skygge for den
reaktive.

## Taster og musen

`on_key` får en [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` er hele tasten (`"ctrl+shift+f6"`),
`matches()` sammenligner med specifikationer, `char` er den indtastede tekst, `is_printable` siger, om den skal
indsættes.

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

`on_mouse_click` får en [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) i **widgettens egne
koordinater**. Den er hver eneste musemelding, også bevægelser og hjulet, så kontrollér `action` og `button`.
Et dobbeltklik kommer som en `DoubleClickEvent` (`on_double_click`) efter sit tryk; en indsætning som en `PasteEvent`
(`on_paste`), der tilbydes fokusstien ligesom en tast.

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

Taster bundet til kommandoer er et bedre værktøj end en lang `on_key`; se
[Hændelser, kommandoer og taster](05-events-commands-keys.md).

## Modale widgets og overlays

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) tilføjer en widget som rodens sidste
barn, oven på alt andet. En widget med `modal = True` tager alt input, mens den er monteret: fokus bliver inde i den,
klik uden for den når intet, og programmets egen tastetabel træder til side. Når den fjernes, gives fokus tilbage.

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

Dialogbokse, vinduer og menuer er bygget på dette; navml's `Dialog.execute()` lægger sig selv som overlay og svarer,
når den lukkes ([Dialogbokse og kontrolelementer](09-dialogs-and-controls.md)). En dialogboks' geometri skal være
bundet af samme grund som popuppens her.

## Markøren

Terminalens markør vises kun dér, hvor en widget på fokusstien beder om den.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) returnerer `(x, y)` i widgettens egne
koordinater eller `None`. Dens form er stilegenskaben [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
