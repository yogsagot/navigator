<!-- source: 80b88576cd08 -->
# Widgetek

A [`Widget`](../../reference/navkit/widget.md#widget) egy téglalap egy fában. Saját maga rajzolja ki a celláit,
átveheti a billentyűzetet, és megkapja a neki szánt egéreseményeket. A képernyőn minden ilyen, egy panelsor
keretétől az egész asztalig.

## Geometria

Az `x`, `y`, `width` és `height` reaktív, és **a szülőhöz viszonyított**. A gyökér a képernyő origójában áll.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Az alkalmazás minden átméretezéskor meghívja a gyökéren a
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) metódust. Alapértelmezés szerint egy widget
a teljes területet elfoglalja és átadja a gyermekeinek, kikerülve minden oldalt, amelyen kötés van. Ezért **a
Pythonból elhelyezett widget megköti az oldalait** ahelyett, hogy értéket adna nekik, különben az első elrendezés
akkorára teszi, mint a szülője:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

A [`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
a [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) és
a [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [kötések](04-reactive.md) rövidítései; bármely
más alak egy saját `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Jelölőnyelvben a geometriát tulajdonságok és `anchors:` adják meg, és mindez kötés.

## Rajzolás

A [`render(surface)`](../../reference/navkit/widget.md#widgetrender) kirajzolja a widgetet, de a gyermekeit nem. A
[`Surface`](../../reference/navkit/screen.md#surface) pontosan a widgetet fedi le, ezért a `0, 0` ponttól rajzoljon;
ami kívül esik, azt nem lehet elérni.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- A [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) egy téglalapot tölt ki.
- A [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) egy karakterláncot
  rajzol ki, és visszaadja a felhasznált cellák számát.
- A [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) egy karakterláncot
  rajzol ki több stílusban, `(text, style)` párokként megadva.
- A [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) keretet rajzol.

**Szöveget a `draw_text`/`draw_runs` hívással rajzoljon, soha ne cellánként.** Ezek rendezik el a héber és arab
szöveget, a széles karaktereket és a kombináló jeleket, és jobbról balra író képernyőn tükröznek. Egy kiemelt betűs
felirat egyetlen `draw_runs` hívás:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

A színek a stíluslapból jönnek: `self.style` a widgethez, `self.part_style("row", selected=True)` egy általa
rajzolt, névvel ellátott részhez (lásd: [Stíluslapok](06-stylesheets.md)).
A [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) a gyermekek fölé rajzol, olyan díszítéshez,
amelynek felül kell lennie.

## A fa

Az [`add(child)`](../../reference/navkit/widget.md#widgetadd) hozzáfűzi és visszaadja a gyermeket; az utolsó gyermek
van felül. A [`remove(child)`](../../reference/navkit/widget.md#widgetremove) leválasztja a gyermeket és mindent,
ami alatta van. A `parent` és a `children` az, aminek a neve mondja.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Egy gyermek a konstruktorban is megkaphatja a szülőjét: `Label(parent=dialog)`.

## Életciklus: `mounted()` és `unmounting()`

Egy widget addig *csatlakoztatott*, amíg egy alkalmazás fájában van
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
A [`mounted()`](../../reference/navkit/widget.md#widgetmounted) akkor hívódik meg, amikor csatlakozik (előbb a
szülőké), az [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) közvetlenül a távozása előtt (előbb
a gyermekeké). Mindkettő sima szinkron metódus.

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

Az effektek is a `mounted()` metódusban jönnek létre; a `remove()` megszünteti őket (lásd:
[Reaktív értékek](04-reactive.md)).

## Fókusz

A billentyűk az [`Application.focused`](../../reference/navkit/application.md#applicationfocused) widgethez
kerülnek. Az a widget, amely kéri őket, beállítja a `can_focus = True` értéket, és a
[`focus()`](../../reference/navkit/widget.md#widgetfocus) hívással veszi át a billentyűzetet.
A [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) a tabulátorsorrendben lép tovább (a látható,
fókuszálható widgetek fabeli sorrendjében).

A billentyű először a fókuszban lévő widgethez kerül, majd sorra az összes ősének, amíg egy kezelő `True` értéket nem
ad vissza. Ha semmi sincs fókuszban, csak a gyökérhez jut el.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

A `can_focus` értékét az `__init__` metódusban vagy jelölőnyelvben állítsa be, soha ne sima osztályattribútumként:
az eltakarná a reaktívat.

## Billentyűk és az egér

Az `on_key` egy [`KeyEvent`](../../reference/navkit/events.md#keyevent) objektumot kap: a `name` a teljes billentyű
(`"ctrl+shift+f6"`), a `matches()` leírásokkal hasonlít össze, a `char` a begépelt szöveg, az `is_printable` pedig
megmondja, hogy be kell-e szúrni.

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

Az `on_mouse_click` egy [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) objektumot kap, **a
widget saját koordinátáiban**. Ez minden egérjelentés, a mozgást és a görgőt is beleértve, ezért ellenőrizze az
`action` és a `button` értékét.
A dupla kattintás a lenyomása után `DoubleClickEvent` eseményként (`on_double_click`) érkezik; a beillesztés
`PasteEvent` eseményként (`on_paste`), amelyet a billentyűkhöz hasonlóan a fókuszútvonal kap meg.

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

A parancsokhoz kötött billentyűk jobb eszközt jelentenek, mint egy hosszú `on_key`; lásd:
[Események, parancsok és billentyűk](05-events-commands-keys.md).

## Modális widgetek és rátétek

Az [`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) a gyökér utolsó gyermekeként
ad hozzá egy widgetet, minden más fölé. A `modal = True` beállítású widget, amíg csatlakoztatva van, minden bevitelt
magához vesz: a fókusz benne marad, a rajta kívüli kattintások semmit sem érnek el, és az alkalmazás saját
billentyűtáblája félreáll. Eltávolításakor visszaadja a fókuszt.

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

A párbeszédablakok, az ablakok és a menük erre épülnek; a navml `Dialog.execute()` metódusa rátétként jeleníti meg
magát, és bezáráskor válaszol ([Párbeszédablakok és vezérlőelemek](09-dialogs-and-controls.md)). Egy párbeszédablak
geometriáját ugyanazért kell megkötni, mint az itteni felugró ablakét.

## A kurzor

A terminál kurzora csak ott látszik, ahol a fókuszútvonal egy widgetje kéri.
A [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) a widget saját koordinátáiban adja
vissza az `(x, y)` párt, vagy `None` értéket. Az alakja a [`caret`](../../reference/navkit/widget.md#widgetcaret)
stílustulajdonság.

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
