<!-- source: 80b88576cd08 -->
# Уиджети

[`Widget`](../../reference/navkit/widget.md#widget) е правоъгълник в дърво. Той сам изрисува клетките си, може да
поема клавиатурата и получава насочените към него събития от мишката. Всичко на екрана -- от рамката на ред в панела
до целия работен плот -- е уиджет.

## Геометрия

`x`, `y`, `width` и `height` са реактивни и **относителни спрямо родителя**. Коренът е в началото на координатите на
екрана.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Приложението извиква [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) върху корена при всяка
промяна на размера. По подразбиране уиджетът заема цялата площ и я предава на децата си, като заобикаля всяка
страна, която носи обвързване. Затова **уиджет, поставен от Python, обвързва страните си**, вместо да им присвоява
стойности, иначе първата подредба го прави голям колкото родителя му:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) и
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) са съкращения за [обвързвания](04-reactive.md);
всяка друга форма е ваш собствен `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

В маркирането геометрията се записва като свойства и `anchors:` и цялата е обвързана.

## Изрисуване

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) изрисува уиджета, но не и децата му.
[`Surface`](../../reference/navkit/screen.md#surface) покрива точно уиджета, затова рисувайте от `0, 0`; нищо извън
него не е достъпно.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) запълва правоъгълник.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) изрисува един низ
  и връща броя на заетите клетки.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) изрисува един низ в
  няколко стила, зададени като двойки `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) рисува рамка.

**Изрисувайте текст с `draw_text`/`draw_runs`, никога клетка по клетка.** Те подреждат иврит и арабски, широки
знаци и комбиниращи знаци и огледално обръщат текста на екран отдясно наляво. Надпис с откроена буква е едно
извикване на `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Цветовете идват от стиловия лист: `self.style` за уиджета, `self.part_style("row", selected=True)` за именувана
част, която той изрисува (вижте [Стилови листове](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) рисува върху децата, за украса, която трябва
да е най-отгоре.

## Дървото

[`add(child)`](../../reference/navkit/widget.md#widgetadd) добавя детето накрая и го връща; последното дете е
най-отгоре. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) откача него и всичко под него. `parent` и
`children` са точно това, което казват имената им.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Детето може да получи родителя си и в конструктора: `Label(parent=dialog)`.

## Жизнен цикъл: `mounted()` и `unmounting()`

Уиджетът е *монтиран*, докато се намира в дървото на приложение
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) се извиква, щом той се присъедини (първо родителите);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- точно преди да напусне (първо децата). И двата
са обикновени синхронни методи.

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

Ефектите също се създават в `mounted()`; `remove()` ги унищожава (вижте [Реактивни стойности](04-reactive.md)).

## Фокус

Клавишите отиват към [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Уиджет,
който ги иска, задава `can_focus = True` и поема клавиатурата с
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) се придвижва по реда на обхождане с Tab
(видимите уиджети, които могат да получат фокус, в реда им в дървото).

Клавишът отива първо към уиджета с фокус, после към всеки от предците му, докато някой обработчик не върне `True`.
Когато нищо няма фокус, той стига само до корена.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Задавайте `can_focus` в `__init__` или с маркиране, никога като обикновен атрибут на класа: това би засенчило
реактивния.

## Клавиши и мишка

`on_key` получава [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` е целият клавиш
(`"ctrl+shift+f6"`), `matches()` сравнява със спецификации, `char` е въведеният текст, `is_printable` казва дали да
бъде вмъкнат.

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

`on_mouse_click` получава [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) в **собствените
координати на уиджета**. Това е всяко съобщение от мишката, включително движенията и колелцето, затова проверявайте
`action` и `button`. Двойното щракване пристига като `DoubleClickEvent` (`on_double_click`) след натискането си;
поставянето от буфера -- като `PasteEvent` (`on_paste`), предложено по пътя на фокуса като клавиш.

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

Клавишите, обвързани с команди, са по-добър инструмент от дълъг `on_key`; вижте
[Събития, команди и клавиши](05-events-commands-keys.md).

## Модални уиджети и наслагвания

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) добавя уиджет като последно дете
на корена, над всичко останало. Уиджет с `modal = True` поема целия вход, докато е монтиран: фокусът остава в него,
щракванията извън него не стигат до нищо, а собствената таблица с клавиши на приложението се отдръпва. Премахването
му връща фокуса обратно.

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

Диалоговите прозорци, прозорците и менютата са изградени върху това; `Dialog.execute()` на navml се наслагва и
отговаря, когато диалогът се затвори ([Диалогови прозорци и контроли](09-dialogs-and-controls.md)). Геометрията на
диалоговия прозорец трябва да бъде обвързана по същата причина като тази на изскачащия прозорец тук.

## Курсорът

Курсорът на терминала се показва само там, където го поиска уиджет по пътя на фокуса.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) връща `(x, y)` в собствените
координати на уиджета или `None`. Формата му е свойството на стила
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
