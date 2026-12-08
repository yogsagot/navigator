<!-- source: 80b88576cd08 -->
# Виџети

[`Widget`](../../reference/navkit/widget.md#widget) је правоугаоник у стаблу. Сам исцртава своје ћелије, може да преузме тастатуру и прима догађаје миша упућене њему. Све на екрану, од оквира реда у панелу до целе радне површи, јесте виџет.

## Геометрија

`x`, `y`, `width` и `height` су реактивни и **релативни у односу на родитеља**. Корен стоји у исходишту екрана.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Апликација позива [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) над кореном при свакој промени величине. Подразумевано виџет заузима целу површину и предаје је својој деци, заобилазећи сваку страну која носи везивање (binding). Зато **виџет постављен из Python-а везује своје стране** уместо да их додељује, иначе га први распоред учини великим колико и родитељ:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect), [`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) и [`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) су скраћенице за [везивања](04-reactive.md); сваки други облик је ваш сопствени `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

У означавању се геометрија пише као својства и `anchors:`, и сва је везана.

## Исцртавање

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) исцртава виџет, али не и његову децу. [`Surface`](../../reference/navkit/screen.md#surface) покрива тачно виџет, па исцртавајте од `0, 0`; ништа изван њега није доступно.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) попуњава правоугаоник.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) исцртава један низ и враћа број искоришћених ћелија.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) исцртава један низ у више стилова, задат као парови `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) црта оквир.

**Текст исцртавајте помоћу `draw_text`/`draw_runs`, никада ћелију по ћелију.** Они распоређују хебрејски и арапски, широке знакове и комбинујуће знаке, и пресликавају на екрану здесна налево. Натпис са истакнутим словом је један позив `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Боје долазе из табеле стилова: `self.style` за виџет, `self.part_style("row", selected=True)` за именовани део који исцртава (видите [Табеле стилова](06-stylesheets.md)). [`render_after()`](../../reference/navkit/widget.md#widgetrender_after) исцртава преко деце, за украс који мора да стоји на врху.

## Стабло

[`add(child)`](../../reference/navkit/widget.md#widgetadd) додаје дете на крај и враћа га; последње дете је на врху. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) одваја њега и све испод њега. `parent` и `children` су оно што им име каже.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Детету се родитељ може дати и у конструктору: `Label(parent=dialog)`.

## Животни циклус: `mounted()` и `unmounting()`

Виџет је *монтиран* док је у стаблу неке апликације ([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)). [`mounted()`](../../reference/navkit/widget.md#widgetmounted) се позива чим се придружи (прво родитељи); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) непосредно пре него што оде (прво деца). Обе су обичне синхроне методе.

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

И ефекти се праве у `mounted()`; `remove()` их ослобађа (видите [Реактивне вредности](04-reactive.md)).

## Фокус

Тастери иду виџету [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Виџет који их жели поставља `can_focus = True` и преузима тастатуру методом [`focus()`](../../reference/navkit/widget.md#widgetfocus). [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) се помера дуж редоследа табулације (видљиви виџети који могу да приме фокус, редом у стаблу).

Тастер прво иде виџету у фокусу, затим сваком од његових предака, док неки руковалац не врати `True`. Кад ништа није у фокусу, стиже само до корена.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` постављајте у `__init__` или у означавању, никада као обичан атрибут класе: он би заклонио реактивни.

## Тастери и миш

`on_key` добија [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` је цео тастер (`"ctrl+shift+f6"`), `matches()` пореди са спецификацијама, `char` је откуцани текст, `is_printable` каже да ли га треба уметнути.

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

`on_mouse_click` добија [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) у **сопственим координатама виџета**. То је сваки извештај миша, укључујући померања и точкић, па проверите `action` и `button`. Двоструки клик стиже као `DoubleClickEvent` (`on_double_click`) после свог притиска; лепљење као `PasteEvent` (`on_paste`), који се нуди путањи фокуса као тастер.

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

Тастери везани за наредбе бољи су алат од дугачког `on_key`; видите [Догађаји, наредбе и тастери](05-events-commands-keys.md).

## Модални виџети и прекривачи

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) додаје виџет као последње дете корена, изнад свега. Виџет са `modal = True` прима сав унос док је монтиран: фокус остаје у њему, кликови изван њега не стижу нигде, а сопствена табела тастера апликације се склања. Његово уклањање враћа фокус назад.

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

На овоме су изграђени дијалози, прозори и менији; navml-ов `Dialog.execute()` прекрива екран собом и одговара кад се затвори ([Дијалози и контроле](09-dialogs-and-controls.md)). Геометрија дијалога мора бити везана из истог разлога као геометрија искачућег прозора овде.

## Курсор

Курсор терминала приказује се само тамо где га тражи неки виџет на путањи фокуса. [`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) враћа `(x, y)` у сопственим координатама виџета, или `None`. Његов облик је својство стила [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
