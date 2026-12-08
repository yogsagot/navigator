<!-- source: 80b88576cd08 -->
# Widgeti

[`Widget`](../../reference/navkit/widget.md#widget) je pravokutnik u stablu. Sam iscrtava svoje ćelije, može preuzeti
tipkovnicu i prima događaje miša usmjerene na nj. Sve na zaslonu, od okvira retka ploče do cijele radne površine,
jedan je widget.

## Geometrija

`x`, `y`, `width` i `height` reaktivni su i **relativni u odnosu na roditelja**. Korijen stoji u ishodištu zaslona.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikacija pri svakoj promjeni veličine poziva [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)
na korijenu. Prema zadanom widget zauzima cijelo područje i predaje ga djeci, zaobilazeći svaku stranicu koja nosi
vezanje (binding). Zato **widget postavljen iz Pythona veže svoje stranice** umjesto da ih dodjeljuje, inače ga prvi
raspored učini velikim kao roditelj:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) i
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) prečaci su za [vezanja](04-reactive.md); svaki
drugi oblik vaš je vlastiti `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

U označavanju se geometrija piše kao svojstva i `anchors:`, i sva je vezana.

## Iscrtavanje

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) iscrtava widget, ali ne i njegovu djecu.
[`Surface`](../../reference/navkit/screen.md#surface) pokriva točno widget, pa iscrtavajte od `0, 0`; ništa izvan
njega nije dostupno.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ispunjava pravokutnik.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) iscrtava jedan niz
  znakova i vraća broj upotrijebljenih ćelija.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) iscrtava jedan niz znakova
  u više stilova, zadanih kao parovi `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) crta okvir.

**Tekst iscrtavajte pomoću `draw_text`/`draw_runs`, nikad ćeliju po ćeliju.** One raspoređuju hebrejski i arapski,
široke znakove i kombinirajuće dijakritike te se zrcale na zaslonu zdesna nalijevo. Natpis s istaknutim slovom jedan
je poziv `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Boje dolaze iz stilske tablice: `self.style` za widget, `self.part_style("row", selected=True)` za imenovani dio koji
iscrtava (vidi [Stilske tablice](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) iscrtava preko djece, za ukras koji mora
biti na vrhu.

## Stablo

[`add(child)`](../../reference/navkit/widget.md#widgetadd) dodaje dijete na kraj i vraća ga; posljednje je dijete na
vrhu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) odvaja ga zajedno sa svime ispod njega.
`parent` i `children` su ono što kažu.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Dijete može dobiti roditelja i u konstruktoru: `Label(parent=dialog)`.

## Životni ciklus: `mounted()` i `unmounting()`

Widget je *montiran* dok je u stablu aplikacije
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) poziva se kad se pridruži (najprije roditelji);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) netom prije nego što ode (najprije djeca). Obje su
obične sinkrone metode.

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

Efekti se također stvaraju u `mounted()`; `remove()` ih uklanja (vidi [Reaktivne vrijednosti](04-reactive.md)).

## Fokus

Tipke idu widgetu [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widget koji ih
želi postavlja `can_focus = True` i preuzima tipkovnicu pomoću [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) pomiče fokus redoslijedom tabulatora (vidljivi
widgeti koji mogu primiti fokus, redoslijedom stabla).

Tipka ide najprije widgetu s fokusom, zatim svakom njegovom pretku, dok neki rukovatelj ne vrati `True`. Kad ništa
nema fokus, stiže samo do korijena.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` postavite u `__init__` ili u označavanju, nikad kao običan atribut klase: on bi zasjenio reaktivni.

## Tipke i miš

`on_key` dobiva [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` je cijela tipka (`"ctrl+shift+f6"`),
`matches()` uspoređuje sa specifikacijama, `char` je upisani tekst, `is_printable` kaže treba li ga umetnuti.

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

`on_mouse_click` dobiva [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) u **vlastitim
koordinatama widgeta**. To je svaka dojava miša, uključujući pomake i kotačić, pa provjerite `action` i `button`.
Dvostruki klik stiže kao `DoubleClickEvent` (`on_double_click`) nakon svojeg pritiska; lijepljenje kao `PasteEvent`
(`on_paste`), koji se nudi putanji fokusa kao i tipka.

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

Tipke vezane uz naredbe bolji su alat od dugačkog `on_key`; vidi
[Događaji, naredbe i tipke](05-events-commands-keys.md).

## Modalni widgeti i slojevi

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) dodaje widget kao posljednje dijete
korijena, iznad svega. Widget s `modal = True` preuzima sav unos dok je montiran: fokus ostaje unutar njega, klikovi
izvan njega ne dosežu ništa, a vlastita tablica tipki aplikacije se povlači. Njegovo uklanjanje vraća fokus.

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

Dijaloški okviri, prozori i izbornici izgrađeni su na tome; navml-ov `Dialog.execute()` stavlja sam sebe u sloj i
odgovara kad se zatvori ([Dijaloški okviri i kontrole](09-dialogs-and-controls.md)). Geometrija dijaloškog okvira
mora biti vezana iz istog razloga kao i geometrija skočnog prozora ovdje.

## Pokazivač

Pokazivač terminala prikazuje se samo ondje gdje ga traži neki widget na putanji fokusa.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vraća `(x, y)` u vlastitim koordinatama
widgeta ili `None`. Njegov oblik zadaje stilsko svojstvo [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
