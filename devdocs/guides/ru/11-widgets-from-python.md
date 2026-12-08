<!-- source: 5d5c54aadec6 -->
# Виджеты из Python

Всё, что делает разметка, можно сделать на Python: разметка лишь генерирует Python. На этой странице виджеты
создаются, изменяются, привязываются, находятся, получают фокус и удаляются в коде, а в конце разбираются правила, о которые
легко споткнуться.

## Создание

Каждый [`Widget`](../../reference/navkit/widget.md#widget) принимает свою геометрию и `parent` как именованные
аргументы. Компонент принимает также каждое объявленное им свойство:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Каждый дочерний элемент, который строит разметка компонента, уже существует после конструктора: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Добавление и размещение

`parent.add(child)` (или `parent=` в конструкторе) присоединяет виджет. Виджет, добавленный к уже показанному на
экране, сразу компонуется и монтируется.

Обычный родитель `Widget` раскладывает дочерние элементы по своему размеру, если только сторона не **привязана**.
Чтобы разместить дочерний элемент самому, привяжите его:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Дочерние элементы компонента из разметки (`Dialog`, `Window`) сохраняют то, что им задано: компонент никогда не
раскладывает свои дочерние элементы сам.

## Собственный виджет, запущенный без экрана

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Каждый обработчик `on_*` — `async def`; синхронный отвергается при создании класса.
- Обработчик возвращает True, когда он обработал событие.
- Реактивный атрибут, записанный где угодно, перерисовывает всё, что его читало.

## Изменение свойств

Присвойте реактивный атрибут, и всё, что его читает, последует за ним. Две вещи отвергаются или проходят незамеченными:

- **Присваивание поверх действующей привязки выбрасывает исключение.** Сначала вызовите `unbind()`.
- **Коллекцию нужно заменить, а не изменить на месте**, чтобы это считалось изменением: `w.items = [*w.items, "new"]`,
  но никогда не `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` называет атрибут по его объявлению (`Widget.width`, `Label.text`), а не строкой.

**Уступающая** (yielding) привязка — это значение по умолчанию, которое обычное присваивание заменяет, а не
отвергается. Переведённые подписи разметки привязаны именно так, поэтому `dialog.ok.text = "~S~ave"` работает поверх
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Внешний вид виджета задаётся через `inline_style` или `merge_style()`; его `style` — вычисляемое значение, и
присвоить его нельзя.

## Эффекты размещаются в `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) выполняет функцию сейчас и снова всякий раз, когда меняется то,
что она прочитала. Удаление виджета уничтожает его эффекты, поэтому виджет, который можно удалить и вернуть обратно
(каждый диалог, каждое окно), объявляет их в [`mounted()`](../../reference/navkit/widget.md#widgetmounted), который
выполняется при каждом присоединении. Всё, что находится вне реактивного графа (таймер, процесс), освобождайте в
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Вне работающего цикла вызывайте `settle()` из `navigator.testing` между изменением и чтением того, что сделал эффект.

## Поиск виджетов

Языка запросов нет; дерево — это обычные атрибуты.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Чтобы добраться до | Используйте |
|---|---|
| дочернего элемента из разметки | его `id` как атрибут: `dialog.ok`, `field.entry` |
| дерева | `widget.children`, `widget.parent` |
| приложения | `widget.application` (None, пока виджет не присоединён) |
| того, у кого клавиатура | `app.focused` |
| диалога или меню наверху | `app.modal` |
| окон | `desktop.windows()`, `desktop.active_window` |
| элементов управления диалога | `dialog.controls()` |

`Widget.name` — это то, чему соответствует селектор `#name` в таблице стилей; это не id.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) передаёт виджету клавиатуру и отвечает, удалось ли это:
виджет должен иметь `can_focus`, быть видимым, не отключённым, присоединённым и находиться внутри верхнего диалога,
если он есть. `app.focus_next()` и `app.focus_next(reverse=True)` — это Tab и Shift+Tab.

**Перемещайте фокус в том же вызове, который меняет то, что показано**, никогда не из эффекта, который выполняется
только после всего пакета событий:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Диалог или окно указывает, какой элемент управления первым получает клавиатуру, через `first_focus` — в разметке или
именованным аргументом.

## Удаление

`parent.remove(child)` размонтирует дочерний элемент и всё под ним, вызывает их `unmounting()`, уничтожает их эффекты
и снимает фокус, если он был внутри. Позже виджет можно добавить снова.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Закрытие окон и диалогов

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Никогда не удаляйте диалог или окно из родителя вручную: `close()` ещё и отвечает тому, кто его ждёт, и активирует
следующее окно.

## Запуск диалогов из обработчиков

Обработчик, который ждёт диалог, замораживает программу: он занимает цикл, который должен отрисовать диалог и
доставлять ему клавиши. Запустите работу через `spawn` и вернитесь:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` требует работающего приложения; на виджете, не присоединённом к нему, он выбрасывает исключение.
