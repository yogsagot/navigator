<!-- source: 5d5c54aadec6 -->
# Віджети з Python

Усе, що робить розмітка, можна зробити в Python: розмітка лише генерує Python. На цій сторінці віджети в коді створюються, змінюються, прив'язуються, знаходяться, отримують фокус і видаляються, а наприкінці зібрано правила, на яких легко спіткнутися.

## Створення

Кожен [`Widget`](../../reference/navkit/widget.md#widget) приймає свою геометрію та `parent` як іменовані аргументи. Компонент приймає також кожну властивість, яку він оголошує:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Кожен дочірній елемент, який будує розмітка компонента, уже існує після конструктора: `dialog.ok`, `dialog.cancel`, `host.entry`.

## Додавання та розміщення

`parent.add(child)` (або `parent=` у конструкторі) приєднує віджет. Віджет, доданий до іншого, який уже на екрані, одразу компонується й монтується.

Звичайний батьківський `Widget` компонує свої дочірні елементи у власний розмір, якщо жодна сторона не **прив'язана**. Щоб розмістити дочірній елемент самостійно, прив'яжіть його:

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

Дочірні елементи компонента з розміткою (`Dialog`, `Window`) зберігають те, що їм задано: компонент ніколи не компонує свої дочірні елементи.

## Власний віджет, запущений без екрана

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

- Кожен обробник `on_*` — це `async def`; синхронний відхиляється ще під час створення класу.
- Обробник повертає True, коли він спожив подію.
- Реактивний атрибут, записаний будь-де, перемальовує все, що його читало.

## Зміна властивостей

Присвойте реактивний атрибут, і все, що його читає, піде за ним. Дві речі відхиляються або пропускаються:

- **Присвоєння поверх живої прив'язки викидає виняток.** Спершу викличте `unbind()`.
- **Колекцію треба замінити, а не змінити на місці**, щоб це вважалося зміною: `w.items = [*w.items, "new"]`, ніколи `w.items.append("new")`.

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

`unbind()` називає атрибут за його оголошенням (`Widget.width`, `Label.text`), а не рядком.

**Поступлива** (yielding) прив'язка — це типове значення, яке звичайне присвоєння замінює, а не відхиляє. Перекладені підписи розмітки прив'язуються саме так, тому `dialog.ok.text = "~S~ave"` працює поверх `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Вигляд віджета задається через `inline_style` або `merge_style()`; його `style` обчислюваний, і присвоїти його не можна.

## Ефекти належать до `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) виконує функцію зараз і знову щоразу, коли змінюється те, що вона прочитала. Видалення віджета знищує його ефекти, тому віджет, який можна видалити й повернути (кожен діалог, кожне вікно), оголошує їх у [`mounted()`](../../reference/navkit/widget.md#widgetmounted), що виконується при кожному приєднанні. Звільняйте все, що поза реактивним графом (таймер, процес), у [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Поза запущеним циклом викликайте `settle()` з `navigator.testing` між зміною і читанням того, що зробив ефект.

## Пошук віджетів

Мови запитів немає; дерево — це звичайні атрибути.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Щоб дістатися до | Використайте |
|---|---|
| дочірнього елемента з розмітки | його `id` як атрибут: `dialog.ok`, `field.entry` |
| дерева | `widget.children`, `widget.parent` |
| застосунку | `widget.application` (None, доки віджет не приєднано) |
| того, що має клавіатуру | `app.focused` |
| діалогу чи меню нагорі | `app.modal` |
| вікон | `desktop.windows()`, `desktop.active_window` |
| елементів керування діалогу | `dialog.controls()` |

`Widget.name` — це те, з чим збігається селектор `#name` у таблиці стилів; це не id.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) передає віджету клавіатуру й відповідає, чи вдалося: віджет має мати `can_focus`, бути видимим, не вимкненим, приєднаним і всередині діалогу нагорі, якщо такий є. `app.focus_next()` і `app.focus_next(reverse=True)` — це Tab і Shift+Tab.

**Переміщуйте фокус у тому самому виклику, який змінює те, що показано**, ніколи з ефекту, який виконується лише після всього пакета подій:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Діалог або вікно вказує, який елемент керування першим отримає клавіатуру, через `first_focus` — у розмітці або як іменований аргумент.

## Видалення

`parent.remove(child)` демонтує дочірній елемент і все під ним, виконує їхні `unmounting()`, знищує їхні ефекти й скидає фокус, якщо він був усередині. Віджет можна пізніше додати знову.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Закриття вікон і діалогів

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ніколи не видаляйте діалог чи вікно з його батьківського елемента вручну: `close()` також відповідає тому, хто на нього чекає, і активує наступне вікно.

## Запуск діалогів з обробників

Обробник, який чекає на діалог, заморожує програму: він утримує цикл, який мав би намалювати діалог і доставити йому клавіші. Запустіть роботу через `spawn` і поверніть керування:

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

`spawn` потребує запущеного застосунку; на віджеті, не приєднаному до нього, він викидає виняток.
