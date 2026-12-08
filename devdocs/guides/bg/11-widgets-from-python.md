<!-- source: 5d5c54aadec6 -->
# Уиджети от Python

Всичко, което прави маркирането, може да се направи и в Python: маркирането само генерира Python. Тази страница
създава, променя, обвързва, намира, фокусира и премахва уиджети в кода и завършва с правилата, които хапят.

## Създаване

Всеки [`Widget`](../../reference/navkit/widget.md#widget) приема геометрията си и `parent` като именувани аргументи.
Компонентът приема и всяко свойство, което декларира:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Всяко дете, което маркирането на компонента изгражда, вече съществува след конструктора: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Добавяне и разполагане

`parent.add(child)` (или `parent=` в конструктора) закача уиджет. Добавен към уиджет, който вече е на екрана, той
веднага се разполага и монтира.

Обикновен родител `Widget` разполага децата си в собствения си размер, освен ако някоя страна не е **обвързана**. За
да поставите дете сами, обвържете го:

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

Децата на компонент от маркиране (`Dialog`, `Window`) запазват това, което им е дадено: компонентът никога не
разполага децата си.

## Собствен уиджет, изпълнен без екран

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

- Всеки обработчик `on_*` е `async def`; синхронен обработчик се отказва още при създаването на класа.
- Обработчикът връща True, когато е консумирал събитието.
- Реактивен атрибут, записан където и да е, прерисува всичко, което го е прочело.

## Промяна на свойства

Присвоете стойност на реактивен атрибут и всичко, което го чете, го следва. Две неща се отказват или се пропускат:

- **Присвояването върху живо обвързване хвърля изключение.** Първо `unbind()`.
- **Колекцията трябва да се замени, а не да се промени на място**, за да се счита за променена:
  `w.items = [*w.items, "new"]`, никога `w.items.append("new")`.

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

`unbind()` посочва атрибута чрез декларацията му (`Widget.width`, `Label.text`), а не чрез низ.

**Отстъпващото** обвързване (yielding) е стойност по подразбиране, която обикновеното присвояване заменя, вместо да
бъде отказано. Преведените надписи от маркирането са обвързани така, затова `dialog.ok.text = "~S~ave"` работи върху
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Външният вид на уиджета се задава с `inline_style` или `merge_style()`; неговият `style` е изчисляван и не може да му
се присвоява.

## Ефектите са в `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) изпълнява функция веднага и отново всеки път, когато се промени
това, което е прочела. Премахването на уиджет унищожава ефектите му, затова уиджет, който може да бъде премахнат и
върнат (всеки диалогов прозорец, всеки прозорец), ги декларира в
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), който се изпълнява при всяко закачане. Освобождавайте
всичко извън реактивния граф (таймер, процес) в [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Извън работещ цикъл извиквайте `settle()` от `navigator.testing` между промяната и четенето на това, което е направил
ефектът.

## Намиране на уиджети

Няма език за заявки; дървото е обикновени атрибути.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| За да стигнете до | Използвайте |
|---|---|
| дете от маркирането | неговия `id` като атрибут: `dialog.ok`, `field.entry` |
| дървото | `widget.children`, `widget.parent` |
| приложението | `widget.application` (None до закачането) |
| това, което има клавиатурата | `app.focused` |
| диалоговия прозорец или менюто най-отгоре | `app.modal` |
| прозорците | `desktop.windows()`, `desktop.active_window` |
| контролите на диалоговия прозорец | `dialog.controls()` |

`Widget.name` е това, на което съответства селектор `#name` в стилов лист; той не е идентификатор (id).

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) дава на уиджета клавиатурата и отговаря дали е успял: той
трябва да има `can_focus`, да е видим, да не е забранен, да е закачен и да е вътре в най-горния диалогов прозорец,
ако има такъв. `app.focus_next()` и `app.focus_next(reverse=True)` са Tab и Shift+Tab.

**Премествайте фокуса в същото извикване, което променя показаното**, никога от ефект, който се изпълнява едва след
целия пакет събития:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Диалоговият прозорец или прозорецът казва коя контрола получава клавиатурата първа чрез `first_focus`, в маркирането
или като именуван аргумент.

## Премахване

`parent.remove(child)` демонтира детето и всичко под него, изпълнява техните `unmounting()`, унищожава ефектите им и
сваля фокуса, ако е бил вътре. Уиджетът може да бъде добавен отново по-късно.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Затваряне на прозорци и диалогови прозорци

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Никога не премахвайте диалогов прозорец или прозорец от родителя му на ръка: `close()` също така отговаря на този,
който го изчаква, и активира следващия прозорец.

## Стартиране на диалогови прозорци от обработчици

Обработчик, който изчаква диалогов прозорец, замразява програмата: той държи цикъла, който трябва да изрисува
диалога и да му доставя клавишите. Стартирайте работата със `spawn` и се върнете:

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

`spawn` се нуждае от работещо приложение; той хвърля изключение за уиджет, който не е закачен към такова.
