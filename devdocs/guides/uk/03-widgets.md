<!-- source: 80b88576cd08 -->
# Віджети

[`Widget`](../../reference/navkit/widget.md#widget) -- це прямокутник у дереві. Він сам малює свої клітинки, може
брати клавіатуру і отримує спрямовані на нього події миші. Усе на екрані, від рамки рядка панелі до всього робочого
столу, -- віджет.

## Геометрія

`x`, `y`, `width` і `height` реактивні й задаються **відносно батьківського віджета**. Корінь стоїть у початку
координат екрана.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Застосунок викликає [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) на корені під час
кожної зміни розміру. Типово віджет займає всю площу й передає її дочірнім віджетам, обминаючи кожну сторону, яка
має прив'язку. Тож **віджет, розміщений із Python, прив'язує свої сторони**, а не присвоює їх, інакше перше
компонування зробить його таким самим великим, як батьківський:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) і
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) -- скорочення для [прив'язок](04-reactive.md);
будь-яку іншу форму задає ваш власний `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

У розмітці геометрію записують властивостями й `anchors:`, і вся вона прив'язана.

## Малювання

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) малює віджет, але не його дочірні віджети.
[`Surface`](../../reference/navkit/screen.md#surface) охоплює точно віджет, тож малюйте від `0, 0`; до того, що
поза ним, дістатися неможливо.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) заповнює прямокутник.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) малює один рядок
  і повертає кількість використаних клітинок.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) малює один рядок кількома
  стилями, заданими парами `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) малює рамку.

**Малюйте текст через `draw_text`/`draw_runs`, ніколи не по одній клітинці.** Вони розкладають іврит і арабську,
широкі символи й комбіновані знаки та віддзеркалюють текст на екрані справа наліво. Підпис із виділеною літерою --
це один виклик `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Кольори беруться з таблиці стилів: `self.style` для віджета, `self.part_style("row", selected=True)` для іменованої
частини, яку він малює (див. [Таблиці стилів](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) малює поверх дочірніх віджетів -- для
оздоблення, яке має бути зверху.

## Дерево

[`add(child)`](../../reference/navkit/widget.md#widgetadd) додає дочірній віджет у кінець і повертає його; останній
дочірній віджет лежить зверху. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) від'єднує його разом
з усім, що під ним. `parent` і `children` -- саме те, що означають їхні назви.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Батьківський віджет можна також передати в конструкторі: `Label(parent=dialog)`.

## Життєвий цикл: `mounted()` і `unmounting()`

Віджет *змонтований*, поки він у дереві застосунку
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) викликається, щойно він приєднався (спершу батьківські);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- перед тим, як він піде (спершу дочірні).
Обидва -- звичайні синхронні методи.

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

Ефекти теж створюються в `mounted()`; `remove()` їх знищує (див. [Реактивні значення](04-reactive.md)).

## Фокус

Клавіші надходять до [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Віджет, якому
вони потрібні, встановлює `can_focus = True` і забирає клавіатуру через
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) переходить за порядком табуляції (видимі
віджети, що можуть мати фокус, у порядку дерева).

Клавіша надходить спершу до віджета з фокусом, потім до кожного з його предків, доки якийсь обробник не поверне
`True`. Коли нічого не має фокуса, вона доходить лише до кореня.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Встановлюйте `can_focus` в `__init__` або в розмітці, ніколи не як звичайний атрибут класу: він затулив би
реактивний.

## Клавіші й миша

`on_key` отримує [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` -- уся клавіша (`"ctrl+shift+f6"`),
`matches()` порівнює зі специфікаціями, `char` -- набраний текст, `is_printable` каже, чи його вставляти.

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

`on_mouse_click` отримує [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) у **власних
координатах віджета**. Це кожне повідомлення миші, разом із рухами й коліщатком, тож перевіряйте `action` і
`button`. Подвійне клацання надходить як `DoubleClickEvent` (`on_double_click`) після свого натискання; вставлення --
як `PasteEvent` (`on_paste`), який передається шляхом фокуса, як клавіша.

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

Клавіші, призначені командам, -- кращий інструмент, ніж довгий `on_key`; див.
[Події, команди і клавіші](05-events-commands-keys.md).

## Модальні віджети й накладання

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) додає віджет останнім дочірнім
віджетом кореня, поверх усього. Віджет із `modal = True` забирає все введення, поки змонтований: фокус лишається
всередині нього, клацання ззовні нікуди не доходять, а власна таблиця клавіш застосунку відступає. Його вилучення
повертає фокус назад.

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

На цьому побудовано діалоги, вікна й меню; `Dialog.execute()` з navml накладає себе і відповідає, коли закривається
([Діалоги та елементи керування](09-dialogs-and-controls.md)). Геометрію діалогу треба прив'язувати з тієї самої
причини, що й геометрію спливного вікна тут.

## Курсор

Курсор термінала показується лише там, де його просить віджет на шляху фокуса.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) повертає `(x, y)` у власних координатах
віджета або `None`. Його форму задає властивість стилю [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
