<!-- source: 6222934c4d1d -->
# Реактивные значения

Реактивный атрибут выглядит как обычный, но помнит, кто его читал. Измените его -- и всё, что из него выведено,
устаревает; виджеты, которые его нарисовали, перерисовываются. Всё это находится в
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Объявление | Что это |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | источник: значение, которое вы присваиваете |
| [`computed`](../../reference/navkit/reactive.md#computed) | значение, выведенное из других и пересчитываемое при чтении после их изменения |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | реактивный атрибут *одного экземпляра*, следующий за выражением |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | побочное действие, повторяемое после изменения его входных значений |

## `reactive` и `computed`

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

Их может нести любой объект с `__dict__`; у [`Widget`](../../reference/navkit/widget.md#widget) изменение любого
реактивного атрибута запрашивает перерисовку. Изменяемое значение по умолчанию задаётся через `factory=`:
`entries: list = reactive(factory=list)`.

**Запись проверяется по аннотации.** `count: int = reactive(0)` отвергает `str` исключением
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (это `TypeError`). Чтобы пропустить
проверку, аннотируйте как `Any` или не аннотируйте вовсе.

## Коллекции нужно заменять

Изменение замечается, когда атрибуту присваивается *другое* значение. Изменить список на месте и присвоить его
обратно -- ничего не изменить.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Вычисляемое значение не может писать

Вычисляемое значение чистое: его могут перевычислить в любой момент, даже посреди отрисовки. Присваивание
реактивного атрибута изнутри него выбрасывает [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
Для этого используйте эффект.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Привязки

`obj.attr = bind(lambda obj: ...)` заставляет атрибут одного экземпляра следовать за выражением. Выражение получает
объект, которому принадлежит атрибут; оно вычисляется лениво и перевычисляется, только когда изменилось что-то из
прочитанного им. Именно в это компилируются выражения свойств в разметке.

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

- **Присваивание значения поверх действующей привязки выбрасывает исключение.** Сначала вызовите `unbind()` или
  присвойте другой `bind()`, чтобы заменить её.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  и [`peek()`](../../reference/navkit/reactive.md#peek) называют атрибут через атрибут его класса (`Widget.width`), а
  не строкой.
- `bind()` для нереактивного атрибута просто сохраняется: ничто за выражением не следует. Это выдаёт его repr,
  `<unassigned binding ...>`.
- Свойство виджета, по которому перемещается сам виджет, например `path` панели, нельзя привязать: оно присваивается
  по мере того, как пользователь переходит. Вместо этого дайте ему начальное значение.

## Эффекты

Эффект выполняется один раз сразу (так он узнаёт, что читает), а затем снова после изменения любого из этих
значений. Он выполняется **после пакета событий, перед отрисовкой**, и никогда посреди обработчика. Он может
присваивать, читать диск через поток и делать что угодно ещё.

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

**Эффектам место в `mounted()`** для любого виджета, который можно удалить и вернуть обратно:
[`remove()`](../../reference/navkit/widget.md#widgetremove) уничтожает эффекты всего поддерева, а возвращённый виджет
монтируется заново. `effect()` возвращает дескриптор, чей `dispose()` останавливает эффект раньше.

Используйте [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), чтобы прочитать значение внутри
эффекта, не завися от него, -- обычно это атрибут, который эффект сейчас присвоит.

## Тестирование без приложения

Когда цикл не запущен, поставленные в очередь эффекты никто не сбрасывает. Тест, который меняет модель напрямую,
вызывает [`settle()`](../../reference/navigator/testing.md#settle) перед проверками.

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
