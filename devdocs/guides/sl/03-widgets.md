<!-- source: 80b88576cd08 -->
# Gradniki

[`Widget`](../../reference/navkit/widget.md#widget) je pravokotnik v drevesu. Sam izriše svoje celice, lahko prevzame tipkovnico in prejema dogodke miške, ki so namenjeni njemu. Vse na zaslonu, od okvira vrstice na plošči do celotnega namizja, je gradnik.

## Geometrija

`x`, `y`, `width` in `height` so reaktivni in **relativni glede na starša**. Koren je v izhodišču zaslona.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikacija ob vsaki spremembi velikosti pokliče [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) na korenu. Privzeto gradnik zavzame celotno območje in ga preda svojim otrokom, pri čemer izpusti vsako stranico, ki ima vezavo. Zato **gradnik, postavljen iz Pythona, svoje stranice veže**, namesto da bi jim prirejal vrednosti, sicer ga že prva postavitev naredi velikega kot njegov starš:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) in [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) so okrajšave za [vezave](04-reactive.md); vsaka druga oblika je vaš lasten `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

V oznakah se geometrija zapiše kot lastnosti in `anchors:`, in vsa je vezana.

## Izris

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) izriše gradnik, ne pa njegovih otrok. [`Surface`](../../reference/navkit/screen.md#surface) pokriva natanko gradnik, zato rišite od `0, 0`; zunaj njega ni mogoče doseči ničesar.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) zapolni pravokotnik.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) izriše en niz in vrne število porabljenih celic.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) izriše en niz v več slogih, podanih kot pari `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) nariše okvir.

**Besedilo izrisujte z `draw_text`/`draw_runs`, nikoli po eno celico naenkrat.** Ti metodi postavita hebrejščino in arabščino, široke znake in kombinirajoča znamenja ter zrcalita na zaslonu od desne proti levi. Napis s poudarjeno črko je en klic `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Barve pridejo iz slogovne datoteke: `self.style` za gradnik, `self.part_style("row", selected=True)` za poimenovani del, ki ga gradnik izriše (glejte [Slogovne datoteke](06-stylesheets.md)). [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) riše čez otroke, za okrasje, ki mora biti na vrhu.

## Drevo

[`add(child)`](../../reference/navkit/widget.md#widgetadd) doda otroka na konec in ga vrne; zadnji otrok je na vrhu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ga odklopi skupaj z vsem pod njim. `parent` in `children` sta to, kar pravita imeni.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Otroku je mogoče starša podati tudi v konstruktorju: `Label(parent=dialog)`.

## Življenjski cikel: `mounted()` in `unmounting()`

Gradnik je *vpet*, dokler je v drevesu aplikacije ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). [`mounted()`](../../reference/navkit/widget.md#widgetmounted) se pokliče, ko se pridruži (najprej starši); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) tik preden odide (najprej otroci). Obe sta navadni sinhroni metodi.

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

Tudi učinki se ustvarijo v `mounted()`; `remove()` jih odstrani (glejte [Reaktivne vrednosti](04-reactive.md)).

## Fokus

Tipke gredo gradniku [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Gradnik, ki jih želi, nastavi `can_focus = True` in prevzame tipkovnico s [`focus()`](../../reference/navkit/widget.md#widgetfocus). [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) se premakne po vrstnem redu tabulatorja (vidni gradniki, ki lahko prejmejo fokus, v vrstnem redu drevesa).

Tipka gre najprej gradniku v fokusu, nato vsakemu od njegovih prednikov, dokler kak obravnavalnik ne vrne `True`. Kadar ni v fokusu nič, doseže le koren.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` nastavite v `__init__` ali v oznakah, nikoli kot navaden atribut razreda: ta bi zasenčil reaktivnega.

## Tipke in miška

`on_key` prejme [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` je celotna tipka (`"ctrl+shift+f6"`), `matches()` primerja z opisi tipk, `char` je natipkano besedilo, `is_printable` pove, ali naj se vstavi.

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

`on_mouse_click` prejme [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) v **koordinatah samega gradnika**. To je vsako sporočilo miške, vključno s premiki in kolescem, zato preverite `action` in `button`. Dvoklik prispe kot `DoubleClickEvent` (`on_double_click`) za svojim pritiskom; lepljenje kot `PasteEvent` (`on_paste`), ki se kot tipka ponudi poti fokusa.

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

Tipke, vezane na ukaze, so boljše orodje kot dolg `on_key`; glejte [Dogodki, ukazi in tipke](05-events-commands-keys.md).

## Modalni gradniki in prekrivni sloji

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) doda gradnik kot zadnjega otroka korena, nad vsem drugim. Gradnik z `modal = True` prevzame ves vhod, dokler je vpet: fokus ostane v njem, kliki zunaj ne dosežejo ničesar, tabela tipk same aplikacije pa se umakne. Ko ga odstranite, se fokus vrne.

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

Na tem so zgrajena pogovorna okna, okna in meniji; navml-ov `Dialog.execute()` se prikaže kot prekrivni sloj in odgovori, ko se zapre ([Pogovorna okna in kontrolniki](09-dialogs-and-controls.md)). Geometrija pogovornega okna mora biti vezana iz istega razloga kot geometrija pojavnega okna tukaj.

## Kazalec

Kazalec terminala je prikazan le tam, kjer ga zahteva gradnik na poti fokusa. [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vrne `(x, y)` v koordinatah samega gradnika ali `None`. Njegovo obliko določa slogovna lastnost [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
