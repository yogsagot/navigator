<!-- source: 80b88576cd08 -->
# Mga widget

Ang isang [`Widget`](../../reference/navkit/widget.md#widget) ay isang parihaba sa isang puno. Iginuguhit nito ang
sarili nitong mga cell, maaari nitong kunin ang keyboard, at tinatanggap nito ang mga mouse event na nakatutok dito.
Ang lahat ng nasa screen, mula sa frame ng isang hilera ng panel hanggang sa buong desktop, ay isang widget.

## Geometry

Reactive ang `x`, `y`, `width` at `height`, at **relatibo sa parent** ang mga ito. Nasa pinagmulan ng screen ang
root.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Tinatawag ng application ang [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sa root sa
bawat pagbabago ng laki. Bilang default, kinukuha ng widget ang buong lugar at ibinibigay ito sa mga child nito,
nilalampasan ang anumang gilid na may binding. Kaya **ang widget na inilagay mula sa Python ay nagba-bind ng mga gilid
nito** sa halip na mag-assign sa mga ito, kung hindi ay gagawin itong kasinlaki ng parent nito ng unang layout:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

Ang [`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) at
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ay mga pinaikling anyo ng mga
[binding](04-reactive.md); ang anumang ibang hugis ay isang sarili mong `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Sa markup, isinusulat ang geometry bilang mga property at `anchors:`, at naka-bind ang lahat ng ito.

## Pag-paint

Iginuguhit ng [`render(surface)`](../../reference/navkit/widget.md#widgetrender) ang widget ngunit hindi ang mga
child nito. Sakop ng [`Surface`](../../reference/navkit/screen.md#surface) ang mismong widget lang, kaya magsimula
sa `0, 0`; walang maaabot sa labas nito.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- Pinupuno ng [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) ang isang parihaba.
- Iginuguhit ng [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) ang
  isang string at ibinabalik ang mga cell na nagamit.
- Iginuguhit ng [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) ang isang
  string sa ilang style, na ibinigay bilang mga pares na `(text, style)`.
- Gumuguhit ng frame ang
  [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box).

**Iguhit ang teksto gamit ang `draw_text`/`draw_runs`, hindi kailanman nang isa-isang cell.** Inaayos ng mga ito ang
Hebrew at Arabic, ang malalapad na character at ang mga combining mark, at sinasalamin ang mga ito sa screen na kanan
pakaliwa. Ang caption na may naka-highlight na titik ay isang tawag sa `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Mula sa stylesheet ang mga kulay: `self.style` para sa widget, `self.part_style("row", selected=True)` para sa isang
pinangalanang part na iginuguhit nito (tingnan ang [Mga stylesheet](06-stylesheets.md)).
Iginuguhit ng [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) ang nasa ibabaw ng mga child,
para sa dekorasyong dapat nasa itaas.

## Ang puno

Idinadagdag ng [`add(child)`](../../reference/navkit/widget.md#widgetadd) ang child sa dulo at ibinabalik ito; nasa
itaas ang huling child. Inaalis ng [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ang child at ang
lahat ng nasa ilalim nito. Ang `parent` at `children` ay ang sinasabi ng mga pangalan nila.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Maaari ring ibigay sa isang child ang parent nito sa constructor: `Label(parent=dialog)`.

## Lifecycle: `mounted()` at `unmounting()`

Naka-*mount* ang isang widget habang nasa puno ito ng isang application
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
Tinatawag ang [`mounted()`](../../reference/navkit/widget.md#widgetmounted) kapag sumali ito (mga parent muna);
ang [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) bago mismo ito umalis (mga child muna).
Pareho silang karaniwang synchronous na method.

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

Sa `mounted()` din ginagawa ang mga effect; dini-dispose ng `remove()` ang mga ito (tingnan ang
[Mga reactive value](04-reactive.md)).

## Focus

Napupunta ang mga key sa [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Ang
widget na gusto ang mga ito ay nagse-set ng `can_focus = True` at kinukuha ang keyboard gamit ang
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
Gumagalaw ang [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) ayon sa tab order (mga widget na
nakikita at maaaring ma-focus, ayon sa pagkakasunod nila sa puno).

Napupunta muna ang key sa widget na naka-focus, pagkatapos ay sa bawat ancestor nito, hanggang may handler na
magbalik ng `True`. Kapag walang naka-focus, ang root lang ang inaabot nito.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

I-set ang `can_focus` sa `__init__` o sa markup, hindi kailanman bilang karaniwang class attribute: matatakpan nito
ang reactive.

## Mga key at ang mouse

Tumatanggap ang `on_key` ng [`KeyEvent`](../../reference/navkit/events.md#keyevent): ang `name` ay ang buong key
(`"ctrl+shift+f6"`), naghahambing ang `matches()` sa mga spec, ang `char` ay ang tekstong na-type, sinasabi ng
`is_printable` kung isisingit ito.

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

Tumatanggap ang `on_mouse_click` ng [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) sa
**sariling mga coordinate ng widget**. Ito ang bawat ulat ng mouse, kasama ang mga paggalaw at ang wheel, kaya
suriin ang `action` at `button`.
Dumarating ang double click bilang `DoubleClickEvent` (`on_double_click`) pagkatapos ng press nito; ang paste bilang
`PasteEvent` (`on_paste`), na iniaalok sa focus path tulad ng isang key.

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

Mas mainam na kasangkapan ang mga key na naka-bind sa mga utos kaysa sa isang mahabang `on_key`; tingnan ang
[Mga event, utos at key](05-events-commands-keys.md).

## Mga modal na widget at mga overlay

Idinadagdag ng [`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) ang isang widget
bilang huling child ng root, nasa ibabaw ng lahat. Kinukuha ng widget na may `modal = True` ang lahat ng input habang
naka-mount ito: nananatili sa loob nito ang focus, walang naaabot ang mga click sa labas nito, at umaatras ang sariling
key table ng application. Ibinabalik ang focus kapag inalis ito.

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

Nakatayo rito ang mga dialog box, window at menu; nag-o-overlay ng sarili nito ang `Dialog.execute()` ng navml at
sumasagot kapag nagsara ito ([Mga dialog box at control](09-dialogs-and-controls.md)). Dapat naka-bind ang geometry
ng isang dialog box sa parehong dahilan ng sa popup dito.

## Ang cursor

Ipinapakita lang ang cursor ng terminal kung saan ito hinihingi ng isang widget sa focus path.
Ibinabalik ng [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) ang `(x, y)` sa sariling
mga coordinate ng widget, o `None`. Ang hugis nito ay ang style property na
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
