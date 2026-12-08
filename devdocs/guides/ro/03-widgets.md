<!-- source: 80b88576cd08 -->
# Widgeturi

Un [`Widget`](../../reference/navkit/widget.md#widget) este un dreptunghi într-un arbore. Își desenează singur
celulele, poate prelua tastatura și primește evenimentele de mouse îndreptate spre el. Tot ce se află pe ecran, de
la cadrul unui rând de panou până la întregul desktop, este un widget.

## Geometrie

`x`, `y`, `width` și `height` sunt reactive și **relative la părinte**. Rădăcina stă în originea ecranului.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplicația apelează [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) pe rădăcină la fiecare
redimensionare. Implicit, un widget ocupă întreaga zonă și o transmite copiilor săi, ocolind orice latură care are o
legare. Așadar **un widget plasat din Python își leagă laturile** în loc să le atribuie, altfel prima aranjare îl
face cât părintele său:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) și
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) sunt prescurtări pentru [legări](04-reactive.md);
orice altă formă este un `bind()` propriu:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

În marcaj, geometria se scrie ca proprietăți și `anchors:`, iar toată este legată.

## Desenare

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) desenează widgetul, dar nu și copiii săi.
[`Surface`](../../reference/navkit/screen.md#surface) acoperă exact widgetul, așa că desenați de la `0, 0`; nimic din
afară nu poate fi atins.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) umple un dreptunghi.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) desenează un șir și
  întoarce numărul de celule folosite.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) desenează un șir în mai
  multe stiluri, date ca perechi `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) desenează un
  chenar.

**Desenați textul cu `draw_text`/`draw_runs`, niciodată câte o celulă.** Ele așază ebraica și araba, caracterele
late și semnele combinate și oglindesc pe un ecran de la dreapta la stânga. O etichetă cu o literă evidențiată este
un singur apel `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Culorile vin din foaia de stil: `self.style` pentru widget, `self.part_style("row", selected=True)` pentru o parte cu
nume pe care o desenează (vedeți [Foi de stil](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) desenează peste copii, pentru decorațiuni care
trebuie să stea deasupra.

## Arborele

[`add(child)`](../../reference/navkit/widget.md#widgetadd) adaugă copilul la sfârșit și îl întoarce; ultimul copil
este deasupra. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) îl desprinde, împreună cu tot ce se
află sub el. `parent` și `children` sunt ceea ce spun numele lor.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Un copil își poate primi părintele și în constructor: `Label(parent=dialog)`.

## Ciclul de viață: `mounted()` și `unmounting()`

Un widget este *montat* cât timp se află în arborele unei aplicații
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) este apelat după ce se alătură (întâi părinții);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) chiar înainte să plece (întâi copiii). Ambele
sunt metode sincrone obișnuite.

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

Efectele se creează tot în `mounted()`; `remove()` le eliberează (vedeți [Valori reactive](04-reactive.md)).

## Focus

Tastele merg la [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un widget care le
vrea setează `can_focus = True` și preia tastatura cu [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) avansează în ordinea Tab (widgeturile vizibile
care pot primi focusul, în ordinea din arbore).

O tastă merge întâi la widgetul cu focus, apoi la fiecare dintre strămoșii săi, până când un handler întoarce
`True`. Când nimic nu are focusul, ajunge doar la rădăcină.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Setați `can_focus` în `__init__` sau din marcaj, niciodată ca atribut de clasă simplu: acesta l-ar ascunde pe cel
reactiv.

## Tastele și mouse-ul

`on_key` primește un [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` este tasta întreagă
(`"ctrl+shift+f6"`), `matches()` compară cu specificații, `char` este textul tastat, `is_printable` spune dacă
trebuie inserat.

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

`on_mouse_click` primește un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) în
**coordonatele proprii ale widgetului**. Este fiecare raport al mouse-ului, inclusiv mișcările și rotița, așa că
verificați `action` și `button`. Un dublu clic sosește ca `DoubleClickEvent` (`on_double_click`) după apăsarea sa; o
lipire ca `PasteEvent` (`on_paste`), oferit căii focusului ca o tastă.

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

Tastele legate de comenzi sunt o unealtă mai bună decât un `on_key` lung; vedeți
[Evenimente, comenzi și taste](05-events-commands-keys.md).

## Widgeturi modale și suprapuneri

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) adaugă un widget ca ultimul copil
al rădăcinii, deasupra tuturor. Un widget cu `modal = True` preia toată intrarea cât timp este montat: focusul
rămâne în interiorul lui, clicurile din afară nu ajung nicăieri, iar tabelul de taste propriu al aplicației se dă la
o parte. Eliminarea lui dă focusul înapoi.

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

Casetele de dialog, ferestrele și meniurile sunt construite pe asta; `Dialog.execute()` din navml se suprapune
singur și răspunde când se închide ([Casete de dialog și controale](09-dialogs-and-controls.md)). Geometria unei
casete de dialog trebuie să fie legată din același motiv ca a ferestrei pop-up de aici.

## Cursorul

Cursorul terminalului este afișat doar acolo unde îl cere un widget de pe calea focusului.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) întoarce `(x, y)` în coordonatele
proprii ale widgetului, sau `None`. Forma lui este proprietatea de stil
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
