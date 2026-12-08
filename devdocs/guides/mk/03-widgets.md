<!-- source: 80b88576cd08 -->
# Виџети

[`Widget`](../../reference/navkit/widget.md#widget) е правоаголник во дрво. Ги исцртува своите ќелии, може да ја
земе тастатурата и ги прима настаните од глувчето насочени кон него. Сè на екранот, од рамката на редот во панелот
до целата работна површина, е виџет.

## Геометрија

`x`, `y`, `width` и `height` се реактивни и **релативни во однос на родителот**. Коренот стои во почетокот на
екранот.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Апликацијата го повикува [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) врз коренот при
секоја промена на големината. Стандардно виџетот ја зазема целата површина и ја предава на своите деца, заобиколувајќи
ја секоја страна што носи врзување. Затоа **виџетот поставен од Python ги врзува своите страни** наместо да им
доделува вредности, инаку првиот распоред го прави голем колку неговиот родител:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) и
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) се кратенки за [врзувања](04-reactive.md); секој
друг облик е ваш сопствен `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Во означувањето геометријата се пишува како својства и `anchors:`, и сета е врзана.

## Исцртување

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) го исцртува виџетот, но не и неговите деца.
[`Surface`](../../reference/navkit/screen.md#surface) го покрива точно виџетот, па исцртувајте од `0, 0`; ништо
надвор од него не може да се достигне.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) пополнува правоаголник.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) исцртува една
  низа и враќа колку ќелии употребила.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) исцртува една низа во
  повеќе стилови, зададени како парови `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) црта рамка.

**Текстот исцртувајте го со `draw_text`/`draw_runs`, никогаш ќелија по ќелија.** Тие ги распоредуваат хебрејскиот
и арапскиот, широките знаци и комбинирачките знаци, и го пресликуваат текстот на екран од десно кон лево. Натпис со
истакната буква е еден повик на `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Боите доаѓаат од листот со стилови: `self.style` за виџетот, `self.part_style("row", selected=True)` за именуван
дел што тој го исцртува (видете [Листови со стилови](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) исцртува преку децата, за украс што мора да
стои одозгора.

## Дрвото

[`add(child)`](../../reference/navkit/widget.md#widgetadd) го додава детето на крајот и го враќа; последното дете е
одозгора. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) го откачува заедно со сè под него.
`parent` и `children` се токму она што кажуваат.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

На детето може да му се даде родителот и во конструкторот: `Label(parent=dialog)`.

## Животен циклус: `mounted()` и `unmounting()`

Виџетот е *монтиран* додека е во дрвото на некоја апликација
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) се повикува штом ќе се приклучи (прво родителите);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) непосредно пред да замине (прво децата). И
двата се обични синхрони методи.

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

И ефектите се создаваат во `mounted()`; `remove()` ги отстранува (видете [Реактивни вредности](04-reactive.md)).

## Фокус

Тастерите одат до [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Виџет што ги
сака поставува `can_focus = True` и ја зема тастатурата со [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) се движи по редоследот на Tab (видливите
виџети што можат да добијат фокус, по редот во дрвото).

Тастерот прво оди до виџетот што има фокус, потоа до секој негов предок, сè додека некој ракувач не врати `True`.
Кога ништо нема фокус, стигнува само до коренот.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Поставете го `can_focus` во `__init__` или со означување, никогаш како обичен атрибут на класата: тој би го
засенил реактивниот.

## Тастери и глувчето

`on_key` добива [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` е целиот тастер (`"ctrl+shift+f6"`),
`matches()` го споредува со описи на тастери, `char` е впишаниот текст, `is_printable` кажува дали да се вметне.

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

`on_mouse_click` добива [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) во **сопствените
координати на виџетот**. Тоа е секој извештај од глувчето, вклучувајќи ги движењата и тркалцето, па проверете ги
`action` и `button`. Двоен клик пристигнува како `DoubleClickEvent` (`on_double_click`) по неговиот притисок;
залепување како `PasteEvent` (`on_paste`), понудено на патеката на фокусот како тастер.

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

Тастерите врзани за команди се подобра алатка од долг `on_key`; видете
[Настани, команди и тастери](05-events-commands-keys.md).

## Модални виџети и прекривки

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) додава виџет како последно дете на
коренот, над сè друго. Виџет со `modal = True` го зема целиот внес додека е монтиран: фокусот останува во него,
кликовите надвор не стигнуваат никаде, а табелата на тастери на самата апликација се повлекува. Отстранувањето го
враќа фокусот назад.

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

Дијалозите, прозорците и менијата се изградени врз ова; `Dialog.execute()` на navml се поставува како прекривка и
одговара кога ќе се затвори ([Дијалози и контроли](09-dialogs-and-controls.md)). Геометријата на дијалогот мора да
биде врзана од истата причина како и онаа на скокачкиот прозорец (popup) овде.

## Курсорот

Курсорот на терминалот се прикажува само таму каде што го бара виџет на патеката на фокусот.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) враќа `(x, y)` во сопствените
координати на виџетот, или `None`. Неговиот облик е својството на стилот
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
