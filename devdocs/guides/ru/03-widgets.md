<!-- source: 80b88576cd08 -->
# Виджеты

[`Widget`](../../reference/navkit/widget.md#widget) -- это прямоугольник в дереве. Он сам рисует свои ячейки, может
принимать клавиатуру и получает адресованные ему события мыши. Всё на экране, от рамки строки панели до всего
рабочего стола, -- виджет.

## Геометрия

`x`, `y`, `width` и `height` реактивны и **отсчитываются от родителя**. Корень стоит в начале координат экрана.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Приложение вызывает [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) у корня при каждом
изменении размера. По умолчанию виджет занимает всю область и передаёт её своим потомкам, обходя стороны, на которых
есть привязка. Поэтому **виджет, размещаемый из Python, привязывает свои стороны**, а не присваивает их, иначе первая
же компоновка сделает его размером с родителя:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) и
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) -- сокращения для [привязок](04-reactive.md); любая
другая форма -- ваш собственный `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

В разметке геометрия записывается свойствами и `anchors:`, и вся она привязана.

## Отрисовка

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) рисует виджет, но не его потомков.
[`Surface`](../../reference/navkit/screen.md#surface) покрывает ровно виджет, поэтому рисуйте от `0, 0`; за его
пределы выйти нельзя.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) заполняет прямоугольник.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) рисует одну строку и
  возвращает число занятых ячеек.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) рисует одну строку
  несколькими стилями, заданными парами `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) рисует рамку.

**Рисуйте текст через `draw_text`/`draw_runs`, никогда не по одной ячейке.** Они раскладывают иврит и арабский,
широкие символы и комбинируемые знаки и зеркалят текст на экране, идущем справа налево. Надпись с выделенной буквой --
это один вызов `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Цвета берутся из таблицы стилей: `self.style` для самого виджета, `self.part_style("row", selected=True)` для
именованной части, которую он рисует (см. [Таблицы стилей](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) рисует поверх потомков -- для украшений,
которые должны лежать сверху.

## Дерево

[`add(child)`](../../reference/navkit/widget.md#widgetadd) добавляет потомка в конец и возвращает его; последний
потомок лежит сверху. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) отсоединяет его вместе со всем,
что под ним. `parent` и `children` -- именно то, что значат их имена.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Потомку можно передать родителя и в конструкторе: `Label(parent=dialog)`.

## Жизненный цикл: `mounted()` и `unmounting()`

Виджет *смонтирован*, пока он находится в дереве приложения
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) вызывается, как только он туда попадает (сначала
родители); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- перед тем как он уйдёт (сначала
потомки). Оба -- обычные синхронные методы.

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

Эффекты тоже создаются в `mounted()`; `remove()` их уничтожает (см. [Реактивные значения](04-reactive.md)).

## Фокус

Клавиши идут к [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Виджет, которому
они нужны, устанавливает `can_focus = True` и забирает клавиатуру вызовом
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) переходит по порядку обхода (видимые виджеты,
способные принять фокус, в порядке дерева).

Клавиша сначала попадает к виджету в фокусе, затем к каждому из его предков, пока какой-нибудь обработчик не вернёт
`True`. Когда в фокусе ничего нет, она доходит только до корня.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Устанавливайте `can_focus` в `__init__` или в разметке, но никогда как обычный атрибут класса: он заслонил бы
реактивный.

## Клавиши и мышь

`on_key` получает [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` -- клавиша целиком
(`"ctrl+shift+f6"`), `matches()` сравнивает с описаниями клавиш, `char` -- набранный текст, `is_printable` говорит,
нужно ли его вставить.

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

`on_mouse_click` получает [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) в **собственных
координатах виджета**. Это любое сообщение мыши, включая перемещения и колесо, поэтому проверяйте `action` и
`button`. Двойной щелчок приходит как `DoubleClickEvent` (`on_double_click`) после своего нажатия; вставка -- как
`PasteEvent` (`on_paste`), который предлагается пути фокуса так же, как клавиша.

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

Клавиши, назначенные командам, -- инструмент лучше, чем длинный `on_key`; см.
[События, команды и клавиши](05-events-commands-keys.md).

## Модальные виджеты и наложения

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) добавляет виджет последним потомком
корня, поверх всего остального. Виджет с `modal = True` забирает весь ввод, пока он смонтирован: фокус остаётся
внутри него, щелчки снаружи ничего не достигают, а собственная таблица клавиш приложения отходит в сторону. Его
удаление возвращает фокус обратно.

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

На этом построены диалоги, окна и меню; `Dialog.execute()` из navml накладывает себя поверх и отвечает, когда
закрывается ([Диалоги и элементы управления](09-dialogs-and-controls.md)). Геометрия диалога должна быть привязана
по той же причине, что и у всплывающего окна здесь.

## Курсор

Курсор терминала показывается только там, где его просит виджет на пути фокуса.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) возвращает `(x, y)` в собственных
координатах виджета или `None`. Его форма -- свойство стиля [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
