<!-- source: 80b88576cd08 -->
# Віджэты

[`Widget`](../../reference/navkit/widget.md#widget) -- гэта прамавугольнік у дрэве. Ён сам малюе свае ячэйкі, можа
забіраць клавіятуру і атрымлівае падзеі мышы, накіраваныя на яго. Усё на экране, ад рамкі радка панэлі да ўсяго
працоўнага стала, -- віджэт.

## Геаметрыя

`x`, `y`, `width` і `height` рэактыўныя і **адносныя да бацькі**. Корань знаходзіцца ў пачатку каардынат экрана.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Праграма выклікае [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) для кораня пры кожнай
змене памеру. Па змаўчанні віджэт займае ўсю вобласць і аддае яе сваім дзецям, абыходзячы кожны бок, які мае
прывязку. Таму **віджэт, размешчаны з Python, прывязвае свае бакі**, а не прысвойвае іх, інакш першая кампаноўка
зробіць яго такім жа вялікім, як бацька:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) і
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) -- скарачэнні для [прывязак](04-reactive.md); любая
іншая форма -- гэта ваш уласны `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

У разметцы геаметрыя запісваецца ўласцівасцямі і `anchors:`, і ўся яна прывязаная.

## Маляванне

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) малюе віджэт, але не яго дзяцей.
[`Surface`](../../reference/navkit/screen.md#surface) пакрывае роўна віджэт, таму малюйце ад `0, 0`; да таго, што
звонку, не дацягнуцца.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) запаўняе прамавугольнік.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) малюе адзін радок і
  вяртае колькасць занятых ячэек.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) малюе адзін радок у
  некалькіх стылях, зададзены парамі `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) малюе рамку.

**Малюйце тэкст праз `draw_text`/`draw_runs`, ніколі не па адной ячэйцы.** Яны размяшчаюць іўрыт і арабскую мову,
шырокія сімвалы і камбінаваныя знакі і адлюстроўваюць тэкст на люстраным экране справа налева. Подпіс з вылучанай
літарай -- гэта адзін выклік `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Колеры бяруцца з табліцы стыляў: `self.style` для віджэта, `self.part_style("row", selected=True)` для названай
часткі, якую ён малюе (гл. [Табліцы стыляў](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) малюе па-над дзецьмі -- для аздобы, якая
павінна ляжаць зверху.

## Дрэва

[`add(child)`](../../reference/navkit/widget.md#widgetadd) дадае дзіця ў канец і вяртае яго; апошняе дзіця ляжыць
зверху. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) адлучае яго і ўсё, што пад ім. `parent` і
`children` -- тое, што яны азначаюць.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Дзіцяці можна таксама перадаць бацьку ў канструктары: `Label(parent=dialog)`.

## Жыццёвы цыкл: `mounted()` і `unmounting()`

Віджэт *змантаваны*, пакуль ён знаходзіцца ў дрэве праграмы
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) выклікаецца, калі ён далучаецца (спачатку бацькі);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- непасрэдна перад тым, як ён сыходзіць
(спачатку дзеці). Абодва -- звычайныя сінхронныя метады.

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

Эфекты таксама ствараюцца ў `mounted()`; `remove()` знішчае іх (гл. [Рэактыўныя значэнні](04-reactive.md)).

## Фокус

Клавішы ідуць да [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Віджэт, якому
яны патрэбны, задае `can_focus = True` і забірае клавіятуру праз
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) перамяшчае фокус па парадку Tab (бачныя
віджэты, здольныя мець фокус, у парадку дрэва).

Клавіша трапляе спачатку да віджэта з фокусам, потым да кожнага з яго продкаў, пакуль нейкі апрацоўшчык не верне
`True`. Калі нічога не мае фокусу, яна даходзіць толькі да кораня.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Задавайце `can_focus` у `__init__` або ў разметцы, ніколі не як звычайны атрыбут класа: ён засланіў бы рэактыўны.

## Клавішы і мыш

`on_key` атрымлівае [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` -- уся клавіша
(`"ctrl+shift+f6"`), `matches()` параўноўвае са спецыфікацыямі, `char` -- набраны тэкст, `is_printable` кажа, ці
трэба яго ўставіць.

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

`on_mouse_click` атрымлівае [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) у **уласных
каардынатах віджэта**. Гэта кожнае паведамленне мышы, уключна з рухамі і колцам, таму правярайце `action` і
`button`. Падвойны пстрык прыходзіць як `DoubleClickEvent` (`on_double_click`) пасля свайго націскання; устаўка --
як `PasteEvent` (`on_paste`), якая прапануецца шляху фокусу, як клавіша.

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

Клавішы, прывязаныя да каманд, -- лепшы інструмент, чым доўгі `on_key`; гл.
[Падзеі, каманды і клавішы](05-events-commands-keys.md).

## Мадальныя віджэты і накладкі

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) дадае віджэт як апошняе дзіця
кораня, па-над усім. Віджэт з `modal = True` забірае ўвесь увод, пакуль ён змантаваны: фокус застаецца ўнутры яго,
пстрыкі звонку нікуды не трапляюць, а ўласная табліца клавіш праграмы адыходзіць убок. Яго выдаленне вяртае фокус
назад.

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

На гэтым пабудаваны дыялогі, вокны і меню; `Dialog.execute()` з navml накладвае сябе і адказвае, калі закрываецца
([Дыялогі і элементы кіравання](09-dialogs-and-controls.md)). Геаметрыя дыялогу павінна быць прывязаная па той жа
прычыне, што і ў выплыўнога акна тут.

## Курсор

Курсор тэрмінала паказваецца толькі там, дзе яго просіць віджэт на шляху фокусу.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) вяртае `(x, y)` ва ўласных
каардынатах віджэта або `None`. Яго форма -- уласцівасць стылю [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
