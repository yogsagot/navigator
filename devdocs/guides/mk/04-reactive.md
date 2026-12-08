<!-- source: 6222934c4d1d -->
# Реактивни вредности

Реактивниот атрибут изгледа како обичен атрибут, но памети кој го прочитал. Променете го, и сè што е изведено од
него застарува; виџетите што го исцртале се исцртуваат повторно. Сето ова се наоѓа во
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Декларација | Што е |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | извор: вредност што ја доделувате |
| [`computed`](../../reference/navkit/reactive.md#computed) | вредност изведена од други, пресметана одново кога ќе се прочита откако тие ќе се променат |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | реактивен атрибут на *една инстанца* што следи израз |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | страничен ефект што се извршува повторно откако ќе се променат неговите влезови |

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

Може да ги носи секој објект со `__dict__`; кај [`Widget`](../../reference/navkit/widget.md#widget) промената на
кој било реактивен атрибут бара повторно исцртување. Променлива стандардна вредност задајте ја со `factory=`:
`entries: list = reactive(factory=list)`.

**Запишувањето се проверува според анотацијата.** `count: int = reactive(0)` одбива `str` со
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`). Анотирајте како `Any`,
или воопшто не анотирајте, за да ја прескокнете проверката.

## Колекциите мора да се заменат

Промената се забележува кога на атрибутот ќе му се додели *различна* вредност. Менувањето на листа на место и
нејзиното повторно доделување не менува ништо.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Пресметаната вредност не смее да запишува

Пресметаната вредност е чиста: може да се изврши одново во секој миг, дури и среде исцртувањето. Доделувањето
реактивен атрибут од неа фрла [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). За тоа користете
ефект.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Врзувања

`obj.attr = bind(lambda obj: ...)` прави атрибутот на една инстанца да следи израз. Изразот го добива објектот на
кој му припаѓа атрибутот; се извршува мрзеливо и одново само кога ќе се промени нешто што го прочитал. Токму во ова
се преведуваат изразите за својства во означувањето.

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

- **Доделувањето вредност преку живо врзување фрла исклучок.** Прво `unbind()`, или доделете друг `bind()` за да
  го замените.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  и [`peek()`](../../reference/navkit/reactive.md#peek) го именуваат атрибутот преку неговиот атрибут на класата
  (`Widget.width`), не со низа.
- `bind()` врз атрибут што не е реактивен едноставно се зачувува: ништо не го следи. Неговиот repr,
  `<unassigned binding ...>`, го открива тоа.
- Својство на виџет низ кое самиот виџет се движи, како `path` на панелот, не може да се врзе: му се доделува
  вредност додека корисникот се движи. Наместо тоа, дајте му почетна вредност.

## Ефекти

Ефектот се извршува еднаш веднаш (така дознава што чита), а потоа повторно откако ќе се промени која било од тие
вредности. Се извршува **по пакетот настани, пред исцртувањето**, никогаш среде ракувач. Смее да доделува вредности,
да го чита дискот преку нишка или што било друго.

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

**Ефектите припаѓаат во `mounted()`** кај секој виџет што може да се отстрани и да се врати:
[`remove()`](../../reference/navkit/widget.md#widgetremove) ги отстранува ефектите на целото поддрво, а вратениот
виџет повторно се монтира. `effect()` враќа рачка чиј `dispose()` го запира порано.

Користете [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) за да прочитате вредност во ефект без
да зависите од неа, обично атрибутот на кој ефектот ќе му додели вредност.

## Тестирање без апликација

Кога не работи циклус, ништо не ги извршува ефектите во редицата. Тест што директно менува модел го повикува
[`settle()`](../../reference/navigator/testing.md#settle) пред да провери.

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
