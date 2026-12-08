<!-- source: 6222934c4d1d -->
# Реактивні значення

Реактивний атрибут виглядає як звичайний атрибут, але пам'ятає, хто його читав. Змініть його -- і все, що з нього
виведено, стає застарілим; віджети, які його малювали, перемальовуються. Усе це міститься в
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Оголошення | Що це |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | джерело: значення, яке ви присвоюєте |
| [`computed`](../../reference/navkit/reactive.md#computed) | значення, виведене з інших, переобчислюється під час читання, коли вони змінилися |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | реактивний атрибут *одного екземпляра*, що стежить за виразом |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | побічний ефект, що виконується знову після зміни його вхідних даних |

## `reactive` і `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Їх може мати будь-який об'єкт із `__dict__`; у [`Widget`](../../reference/navkit/widget.md#widget) зміна будь-якого
реактивного атрибута просить перемалювання. Змінюване типове значення задавайте через `factory=`:
`entries: list = reactive(factory=list)`.

**Запис перевіряється за анотацією.** `count: int = reactive(0)` відхиляє `str` винятком
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (це `TypeError`). Щоб пропустити
перевірку, анотуйте як `Any` або не анотуйте взагалі.

## Колекції треба замінювати

Зміну помічено, коли атрибутові присвоєно *інше* значення. Зміна списку на місці й присвоєння його назад нічого не
змінює.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Обчислюване значення не може записувати

Обчислюване значення чисте: його можуть перевиконати будь-якої миті, навіть посеред малювання. Присвоєння
реактивного атрибута з нього викидає [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Для цього
використовуйте ефект.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Прив'язки

`obj.attr = bind(lambda obj: ...)` змушує атрибут одного екземпляра стежити за виразом. Вираз отримує об'єкт, якому
належить атрибут; він обчислюється ліниво й перевиконується лише тоді, коли змінилося щось, що він прочитав. Саме в
це компілюються вирази властивостей у розмітці.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Присвоєння значення поверх живої прив'язки викидає виняток.** Спершу `unbind()` або присвойте інший `bind()`,
  щоб її замінити.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  і [`peek()`](../../reference/navkit/reactive.md#peek) називають атрибут його атрибутом класу (`Widget.width`), а не
  рядком.
- `bind()` на атрибуті, який не є реактивним, просто зберігається: ніщо за ним не стежить. Це видає його repr,
  `<unassigned binding ...>`.
- Властивість віджета, якою віджет керує сам, як-от `path` панелі, не можна прив'язати: її присвоюють, коли
  користувач переходить. Натомість задайте їй початкове значення.

## Ефекти

Ефект виконується один раз одразу (так він дізнається, що читає), а потім знову після зміни будь-якого з цих
значень. Він виконується **після пакета подій, перед малюванням**, ніколи посеред обробника. Він може присвоювати,
читати диск через потік і будь-що інше.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Ефектам місце в `mounted()`** для будь-якого віджета, який можуть вилучити й повернути:
[`remove()`](../../reference/navkit/widget.md#widgetremove) знищує ефекти всього піддерева, а повернутий віджет
монтується знову. `effect()` повертає дескриптор, чий `dispose()` зупиняє ефект раніше.

Використовуйте [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), щоб прочитати значення всередині
ефекту, не залежачи від нього, -- зазвичай атрибут, який ефект збирається присвоїти.

## Тестування без застосунку

Коли цикл не працює, ніщо не виконує поставлені в чергу ефекти. Тест, що змінює модель напряму, викликає
[`settle()`](../../reference/navigator/testing.md#settle) перед перевірками.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
