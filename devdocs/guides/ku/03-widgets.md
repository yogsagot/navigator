<!-- source: 80b88576cd08 -->
# Widget

[`Widget`](../../reference/navkit/widget.md#widget) çargoşeyek e di darekê de. Ew xaneyên xwe xêz dike, dikare klavyeyê bigire, û bûyerên mişkê yên ku ber bi wê ve hatine armanckirin distîne. Her tiştê li ser dîmenderê, ji çarçoveya rêzeke panelê heta tevahiya sermaseya karê, yek ji wan e.

## Geometrî

`x`, `y`, `width` û `height` reaktîf in û **li gorî dêûbavê** ne. Kok li destpêka dîmenderê ye.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Sepan li her guhertina mezinahiyê [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) li ser kokê gazî dike. Bi awayê standard widgetek tevahiya qadê digire û wê dide zarokên xwe, û ji her aliyê ku girêdanek (binding) lê heye dûr disekine. Ji ber vê **widgetek ku ji Pythonê tê danîn aliyên xwe girê dide** li şûna ku nirxan lê deyne, an na rêzkirina (layout) yekem wê bi qasî dêûbavê wê mezin dike:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) û [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) kurteriyên [girêdanan](04-reactive.md) ne; her şêweyeke din `bind()`eke ya te ye:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Di nîşankirinê de, geometrî wekî taybetmendî (property) û `anchors:` tê nivîsandin, û hemû girêdayî ye.

## Xêzkirin

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) widgetê xêz dike lê ne zarokên wê. [`Surface`](../../reference/navkit/screen.md#surface) tam widgetê dinixumîne, ji ber vê ji `0, 0` dest bi xêzkirinê bike; tiştekî li derve nayê gihandin.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) çargoşeyekê tije dike.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) rêzenivîsekê xêz dike û xaneyên bikaranî vedigerîne.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) rêzenivîsekê bi çend şêwazan xêz dike, ku wekî cotên `(text, style)` têne dayîn.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) çarçoveyekê xêz dike.

**Nivîsê bi `draw_text`/`draw_runs` xêz bike, qet ne xane bi xane.** Ew Îbranî û Erebî, tîpên fireh û nîşanên hevgirtî rêz dikin, û li ser dîmendereke ji rastê ber bi çepê wan wekî neynikê vedigerînin. Sernivîsek bi tîpeke ronîkirî yek gazîkirina `draw_runs` e:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Reng ji pelê şêwazan (stylesheet) tên: `self.style` ji bo widgetê, `self.part_style("row", selected=True)` ji bo beşeke binavkirî ku ew xêz dike (binêre [Pelên şêwazan](06-stylesheets.md)). [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) li ser zarokan xêz dike, ji bo xemlekê ku divê li jor be.

## Dar

[`add(child)`](../../reference/navkit/widget.md#widgetadd) zarokê li dawiyê zêde dike û vedigerîne; zaroka dawîn li jor e. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) wê û her tiştê li bin wê vediqetîne. `parent` û `children` tam ew in ku navên wan dibêjin.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Zarokek dikare dêûbavê xwe di constructorê de jî bistîne: `Label(parent=dialog)`.

## Çerxa jiyanê: `mounted()` û `unmounting()`

Widgetek *mount kirî* ye heta ku di dara sepanekê de be ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). [`mounted()`](../../reference/navkit/widget.md#widgetmounted) carekê tê gazîkirin dema ku ew tevlî dibe (pêşî dêûbav); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) tam berî ku derkeve (pêşî zarok). Her du jî metodên sade yên senkron in.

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

Bandor (effect) jî di `mounted()` de têne çêkirin; `remove()` wan ji holê radike (binêre [Nirxên reaktîf](04-reactive.md)).

## Fokus

Bişkojk diçin [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widgetek ku wan dixwaze `can_focus = True` datîne û bi [`focus()`](../../reference/navkit/widget.md#widgetfocus) klavyeyê digire. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) li ser rêza tabê diçe (widgetên xuya û fokusbar, bi rêza darê).

Bişkojk pêşî diçe widgeta di fokusê de, paşê diçe her yek ji bav û kalên wê, heta ku handlerek `True` vegerîne. Gava tiştek ne di fokusê de be, ew tenê digihîje kokê.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` di `__init__` de an bi nîşankirinê deyne, qet ne wekî atrîbuteke sade ya classê: ew ê ya reaktîf veşêre.

## Bişkojk û mişk

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent)ekê distîne: `name` tevahiya bişkojkê ye (`"ctrl+shift+f6"`), `matches()` bi pênaseyan re berhev dike, `char` nivîsa hatiye nivîsandin e, `is_printable` dibêje ka divê were têxistin an na.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)ekê bi **koordînatên widgetê bi xwe** distîne. Ew her raporeke mişkê ye, tevgerîn û teker jî tê de, ji ber vê `action` û `button` kontrol bike. Du-klîkek piştî pêlêkirina xwe wekî `DoubleClickEvent` (`on_double_click`) tê; pêvekirinek wekî `PasteEvent` (`on_paste`), ku wekî bişkojkekê pêşkêşî rêya fokusê dibe.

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

Bişkojkên ku bi fermanan ve girêdayî ne ji `on_key`eke dirêj amûrek çêtir in; binêre [Bûyer, ferman û bişkojk](05-events-commands-keys.md).

## Widgetên modal û overlay

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) widgetekê wekî zaroka dawîn a kokê zêde dike, li ser her tiştî. Widgetek bi `modal = True` heta ku mount kirî be hemû têketinê digire: fokus di hundirê wê de dimîne, klîkên li derve nagihîjin tiştekî, û tabloya bişkojkan a sepanê bi xwe li aliyekî disekine. Rakirina wê fokusê vedigerîne.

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

Diyalog, pace û menu li ser vê hatine avakirin; `Dialog.execute()` ya navml xwe wekî overlay datîne û dema ku tê girtin bersiv dide ([Diyalog û kontrol](09-dialogs-and-controls.md)). Geometriya diyalogekê divê girêdayî be, ji heman sedemê wekî ya popupa li vir.

## Nîşanker

Nîşankera termînalê tenê li cihê ku widgetek li ser rêya fokusê wê dixwaze tê nîşandan. [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) `(x, y)` bi koordînatên widgetê bi xwe, an `None` vedigerîne. Şêweya wê taybetmendiya şêwazê [`caret`](../../reference/navkit/widget.md#widgetcaret) e.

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
