<!-- source: 6222934c4d1d -->
# Реактивни стойности

Реактивният атрибут изглежда като обикновен атрибут, но помни кой го е прочел. Променете го и всичко, изведено от
него, става остаряло; уиджетите, които са го изрисували, се прерисуват. Всичко това се намира в
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Деклариране | Какво представлява |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | източник: стойност, която присвоявате |
| [`computed`](../../reference/navkit/reactive.md#computed) | стойност, изведена от други, която се преизчислява, когато бъде прочетена след тяхната промяна |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | реактивен атрибут на *една инстанция*, който следва израз |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | страничен ефект, който се изпълнява отново след промяна на входните му данни |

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

Всеки обект с `__dict__` може да ги носи; при [`Widget`](../../reference/navkit/widget.md#widget) промяната на който
и да е реактивен атрибут предизвиква искане за прерисуване. Изменяема стойност по подразбиране се задава с
`factory=`: `entries: list = reactive(factory=list)`.

**Записът се проверява спрямо анотацията.** `count: int = reactive(0)` отказва `str` с
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (един `TypeError`). Анотирайте като `Any`
или изобщо не анотирайте, за да пропуснете проверката.

## Колекциите трябва да се заменят

Промяната се забелязва, когато на атрибута се присвои *различна* стойност. Ако промените списък на място и го
присвоите обратно, нищо не се променя.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Изчисляваната стойност не може да записва

Изчисляваната стойност е чиста: тя може да бъде изпълнена отново във всеки момент, дори по средата на изрисуване.
Присвояването на реактивен атрибут от нея хвърля [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror).
За това използвайте ефект.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Обвързвания

`obj.attr = bind(lambda obj: ...)` кара атрибута на една инстанция да следва израз. Изразът получава обекта, който
притежава атрибута; той се изпълнява мързеливо и отново само когато нещо, което е прочел, се е променило. Точно в
това се компилират изразите за свойства в маркирането.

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

- **Присвояването на стойност върху активно обвързване хвърля изключение.** Първо извикайте `unbind()` или присвоете друг
  `bind()`, който да го замени.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  и [`peek()`](../../reference/navkit/reactive.md#peek) посочват атрибута чрез атрибута на класа му (`Widget.width`),
  а не чрез низ.
- `bind()` върху атрибут, който не е реактивен, просто се съхранява: нищо не го следва. Неговото repr,
  `<unassigned binding ...>`, издава това.
- Свойство на уиджет, по което самият уиджет се придвижва, например `path` на панела, не може да бъде обвързано: то
  се присвоява, докато потребителят се движи. Вместо това му дайте начална стойност.

## Ефекти

Ефектът се изпълнява веднъж веднага (така научава какво чете), а после отново след всяка промяна на някоя от тези
стойности. Той се изпълнява **след пакета от събития, преди изрисуването**, никога по средата на обработчик. Може да
присвоява, да чете диска чрез нишка или каквото и да е друго.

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

**Ефектите са в `mounted()`** за всеки уиджет, който може да бъде премахнат и върнат обратно:
[`remove()`](../../reference/navkit/widget.md#widgetremove) унищожава ефектите на цялото поддърво, а върнатият уиджет
се монтира отново. `effect()` връща манипулатор, чийто `dispose()` го спира по-рано.

Използвайте [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), за да прочетете стойност в ефект, без
да зависите от нея; обикновено това е атрибутът, който ефектът тепърва ще присвои.

## Тестване без приложение

Когато не работи цикъл, нищо не изпълнява ефектите в опашката. Тест, който променя модел директно, извиква
[`settle()`](../../reference/navigator/testing.md#settle), преди да прави проверки.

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
