<!-- source: 80b88576cd08 -->
# Widgetar

En [`Widget`](../../reference/navkit/widget.md#widget) är en rektangel i ett träd. Den ritar sina egna celler, kan ta
tangentbordet och tar emot de mushändelser som riktas mot den. Allt på skärmen, från ramen kring en panelrad till
hela skrivbordet, är en widget.

## Geometri

`x`, `y`, `width` och `height` är reaktiva och **relativa till föräldern**. Roten sitter i skärmens origo.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programmet anropar [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) på roten vid varje
storleksändring. Som standard tar en widget hela ytan och lämnar den vidare till sina barn, och hoppar över varje
sida som har en bindning. Därför **binder en widget som placeras från Python sina sidor** i stället för att tilldela
dem, annars gör den första layouten den lika stor som föräldern:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) och
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) är förkortningar för [bindningar](04-reactive.md);
varje annan form är en egen `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

I märkspråket skrivs geometrin som egenskaper och `anchors:`, och allt är bundet.

## Ritning

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) ritar widgeten men inte dess barn.
[`Surface`](../../reference/navkit/screen.md#surface) täcker exakt widgeten, så rita från `0, 0`; inget utanför går
att nå.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) fyller en rektangel.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) ritar en sträng
  och returnerar antalet använda celler.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) ritar en sträng i flera
  stilar, givna som par `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) ritar en ram.

**Rita text med `draw_text`/`draw_runs`, aldrig en cell i taget.** De ordnar hebreiska och arabiska, breda tecken
och kombinerande tecken, och speglar på en skärm från höger till vänster. En etikett med en markerad bokstav är ett
enda `draw_runs`-anrop:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Färgerna kommer från formatmallen: `self.style` för widgeten, `self.part_style("row", selected=True)` för en
namngiven del som den ritar (se [Formatmallar](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) ritar ovanpå barnen, för dekoration som måste
ligga överst.

## Trädet

[`add(child)`](../../reference/navkit/widget.md#widgetadd) lägger till barnet sist och returnerar det; det sista
barnet ligger överst. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) kopplar loss det och allt
under det. `parent` och `children` är vad de heter.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Ett barn kan också få sin förälder i konstruktorn: `Label(parent=dialog)`.

## Livscykel: `mounted()` och `unmounting()`

En widget är *monterad* medan den finns i ett programs träd
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) anropas när den ansluter (föräldrar först);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) strax innan den lämnar (barn först). Båda är
vanliga synkrona metoder.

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

Effekter skapas också i `mounted()`; `remove()` gör sig av med dem (se [Reaktiva värden](04-reactive.md)).

## Fokus

Tangenter går till [`Application.focused`](../../reference/navkit/application.md#applicationfocused). En widget som
vill ha dem sätter `can_focus = True` och tar tangentbordet med
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) flyttar längs tabbordningen (synliga widgetar
som kan få fokus, i trädets ordning).

En tangent går först till widgeten med fokus, sedan till var och en av dess förfäder, tills en hanterare returnerar
`True`. När inget har fokus når den bara roten.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Sätt `can_focus` i `__init__` eller i märkningen, aldrig som ett vanligt klassattribut: det skulle skugga det
reaktiva.

## Tangenter och musen

`on_key` får en [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` är hela tangenten
(`"ctrl+shift+f6"`), `matches()` jämför med specifikationer, `char` är den inskrivna texten, `is_printable` säger om
den ska infogas.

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

`on_mouse_click` får en [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) i **widgetens egna
koordinater**. Det är varje musrapport, inklusive rörelser och rullhjul, så kontrollera `action` och `button`. Ett
dubbelklick kommer som en `DoubleClickEvent` (`on_double_click`) efter sin nedtryckning; en inklistring som en
`PasteEvent` (`on_paste`), som erbjuds fokusvägen som en tangent.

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

Tangenter bundna till kommandon är ett bättre verktyg än en lång `on_key`; se
[Händelser, kommandon och tangenter](05-events-commands-keys.md).

## Modala widgetar och överlägg

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) lägger till en widget som rotens
sista barn, ovanpå allt annat. En widget med `modal = True` tar all inmatning medan den är monterad: fokus stannar
inuti den, klick utanför når ingenting, och programmets egen tangenttabell kliver åt sidan. När den tas bort lämnas
fokus tillbaka.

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

Dialogrutor, fönster och menyer bygger på detta; navml:s `Dialog.execute()` lägger sig själv som överlägg och svarar
när den stängs ([Dialogrutor och kontroller](09-dialogs-and-controls.md)). En dialogrutas geometri måste vara bunden
av samma skäl som popuprutans här.

## Markören

Terminalens markör visas bara där en widget på fokusvägen ber om den.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) returnerar `(x, y)` i widgetens egna
koordinater, eller `None`. Dess form är stilegenskapen [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
