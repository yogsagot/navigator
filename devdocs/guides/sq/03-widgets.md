<!-- source: 80b88576cd08 -->
# Widget-et

Një [`Widget`](../../reference/navkit/widget.md#widget) është një drejtkëndësh në një pemë. Ai vizaton qelizat e
veta, mund të marrë tastierën, dhe merr ngjarjet e miut që synojnë atë. Çdo gjë në ekran, nga korniza e një rreshti
të panelit deri te i gjithë desktopi, është një i tillë.

## Gjeometria

`x`, `y`, `width` dhe `height` janë reaktive dhe **relative ndaj prindit**. Rrënja qëndron në origjinën e ekranit.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikacioni thërret [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) mbi rrënjën në çdo
ndryshim madhësie. Si parazgjedhje një widget zë gjithë sipërfaqen dhe ua jep fëmijëve të tij, duke anashkaluar çdo
anë që ka një lidhje. Prandaj **një widget i vendosur nga Python i lidh anët e tij** në vend që t'i caktojë, përndryshe
paraqitja e parë e bën aq të madh sa prindi:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) dhe
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) janë shkurtesa për [lidhjet](04-reactive.md); çdo
formë tjetër është një `bind()` i juaji:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Në shënjim, gjeometria shkruhet si veti dhe `anchors:`, dhe e gjitha është e lidhur.

## Vizatimi

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vizaton widget-in, por jo fëmijët e tij.
[`Surface`](../../reference/navkit/screen.md#surface) mbulon saktësisht widget-in, prandaj vizatoni duke nisur nga
`0, 0`; asgjë jashtë tij nuk mund të arrihet.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) mbush një drejtkëndësh.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) vizaton një varg
  dhe kthen qelizat e përdorura.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) vizaton një varg në disa
  stile, të dhëna si çifte `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) vizaton një
  kornizë.

**Vizatojeni tekstin me `draw_text`/`draw_runs`, kurrë qelizë për qelizë.** Ato e radhitin hebraishten dhe arabishten,
karakteret e gjera dhe shenjat ndërthurëse, dhe pasqyrohen në një ekran nga e djathta në të majtë. Një titull me një
shkronjë të theksuar është një thirrje e vetme `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Ngjyrat vijnë nga fleta e stilit: `self.style` për widget-in, `self.part_style("row", selected=True)` për një pjesë
me emër që ai vizaton (shihni [Fletët e stilit](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) vizaton mbi fëmijët, për zbukurime që duhet
të qëndrojnë sipër.

## Pema

[`add(child)`](../../reference/navkit/widget.md#widgetadd) shton dhe kthen fëmijën; fëmija i fundit është sipër.
[`remove(child)`](../../reference/navkit/widget.md#widgetremove) e shkëput atë dhe gjithçka nën të. `parent` dhe
`children` janë ato që thonë emrat.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Një fëmije mund t'i jepet prindi edhe në konstruktor: `Label(parent=dialog)`.

## Cikli i jetës: `mounted()` dhe `unmounting()`

Një widget është *i montuar* sa kohë që ndodhet në pemën e një aplikacioni
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) thirret sapo ai bashkohet (prindërit së pari);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) pak para se të largohet (fëmijët së pari). Të dyja
janë metoda të zakonshme sinkrone.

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

Efektet krijohen gjithashtu në `mounted()`; `remove()` i asgjëson ato (shihni [Vlerat reaktive](04-reactive.md)).

## Fokusi

Tastet shkojnë te [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Një widget që i
do ato cakton `can_focus = True` dhe e merr tastierën me [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) lëviz sipas radhës së tabulimit (widget-et e
dukshme që mund të marrin fokusin, sipas radhës në pemë).

Një tast shkon së pari te widget-i që ka fokusin, pastaj te secili prej paraardhësve të tij, derisa një trajtues të
kthejë `True`. Kur asgjë nuk ka fokusin, ai arrin vetëm te rrënja.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Caktojeni `can_focus` në `__init__` ose me shënjim, kurrë si atribut të thjeshtë klase: ai do ta fshihte atë
reaktivin.

## Tastet dhe miu

`on_key` merr një [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` është i gjithë tasti
(`"ctrl+shift+f6"`), `matches()` krahason me specifikime, `char` është teksti i shtypur, `is_printable` tregon nëse
duhet futur.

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

`on_mouse_click` merr një [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) në **koordinatat e
vetë widget-it**. Ai është çdo raport i miut, përfshirë lëvizjet dhe rrotën, prandaj kontrolloni `action` dhe
`button`. Një klikim i dyfishtë mbërrin si `DoubleClickEvent` (`on_double_click`) pas shtypjes së tij; një ngjitje si
`PasteEvent` (`on_paste`), që i ofrohet shtegut të fokusit si një tast.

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

Tastet e lidhura me komanda janë mjet më i mirë se një `on_key` i gjatë; shihni
[Ngjarjet, komandat dhe tastet](05-events-commands-keys.md).

## Widget-et modale dhe mbishtresat

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) shton një widget si fëmijën e fundit
të rrënjës, mbi gjithçka. Një widget me `modal = True` merr gjithë hyrjen sa kohë që është i montuar: fokusi mbetet
brenda tij, klikimet jashtë nuk arrijnë askund, dhe tabela e tasteve e vetë aplikacionit tërhiqet mënjanë. Heqja e
tij e kthen fokusin mbrapsht.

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

Kutitë e dialogut, dritaret dhe menytë ndërtohen mbi këtë; `Dialog.execute()` i navml-së vendos veten si mbishtresë
dhe përgjigjet kur mbyllet ([Kutitë e dialogut dhe kontrollet](09-dialogs-and-controls.md)). Gjeometria e një
dialogu duhet të jetë e lidhur për të njëjtën arsye si ajo e popup-it këtu.

## Kursori

Kursori i terminalit shfaqet vetëm aty ku e kërkon një widget në shtegun e fokusit.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) kthen `(x, y)` në koordinatat e vetë
widget-it, ose `None`. Forma e tij është vetia e stilit [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
