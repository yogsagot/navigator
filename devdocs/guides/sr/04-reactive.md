<!-- source: 6222934c4d1d -->
# Реактивне вредности

Реактивни атрибут изгледа као обичан атрибут, али памти ко га је прочитао. Промените га, и све што је из њега изведено застарева; виџети који су га исцртали поново се исцртавају. Све ово се налази у [`navkit.reactive`](../../reference/navkit/reactive.md).

| Декларација | Шта је |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | извор: вредност коју додељујете |
| [`computed`](../../reference/navkit/reactive.md#computed) | вредност изведена из других, поново израчуната кад се прочита после њихове промене |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | реактивни атрибут *једне инстанце* који прати израз |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | споредни ефекат који се поново извршава кад се промене његови улази |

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

Може их носити сваки објекат са `__dict__`; на виџету ([`Widget`](../../reference/navkit/widget.md#widget)) промена било ког реактивног атрибута тражи поновно исцртавање. Променљиву подразумевану вредност задајте са `factory=`: `entries: list = reactive(factory=list)`.

**Упис се проверава према анотацији.** `count: int = reactive(0)` одбија `str` изузетком [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (који је `TypeError`). Анотирајте са `Any`, или нимало, да прескочите проверу.

## Колекције се морају заменити

Промена се примећује кад се атрибуту додели *друга* вредност. Мењање листе на месту и њено враћање доделом не мења ништа.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Израчуната вредност не сме да уписује

Израчуната вредност (computed) је чиста: може се поново извршити у било ком тренутку, чак и усред исцртавања. Додела реактивном атрибуту из ње баца [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). За то користите ефекат.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Везивања

`obj.attr = bind(lambda obj: ...)` чини да атрибут једне инстанце прати израз. Израз добија објекат који поседује атрибут; извршава се лењо и поново само кад се промени нешто што је прочитао. У ово се преводе изрази својстава у означавању.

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

- **Додела вредности преко живог везивања баца изузетак.** Прво `unbind()`, или доделите други `bind()` да га замените.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) и [`peek()`](../../reference/navkit/reactive.md#peek) именују атрибут његовим атрибутом класе (`Widget.width`), а не низом.
- `bind()` над атрибутом који није реактиван просто се сачува: ништа га не прати. Његов repr, `<unassigned binding ...>`, то одаје.
- Својство виџета по коме се сам виџет креће, као што је `path` панела, не може се везати: оно се додељује док се корисник креће. Уместо тога му дајте почетну вредност.

## Ефекти

Ефекат се извршава једном одмах (тако сазнаје шта чита), а затим поново после сваке промене тих вредности. Извршава се **после групе догађаја, пре исцртавања**, никада усред руковаоца. Сме да додељује, чита диск преко нити или било шта друго.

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

**Ефектима је место у `mounted()`** за сваки виџет који може бити уклоњен и враћен: [`remove()`](../../reference/navkit/widget.md#widgetremove) ослобађа ефекте целог подстабла, а враћени виџет се поново монтира. `effect()` враћа ручку чији `dispose()` га зауставља раније.

Користите [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) да унутар ефекта прочитате вредност без зависности од ње, обично атрибут који ефекат управо треба да додели.

## Тестирање без апликације

Кад ниједна петља не ради, ништа не извршава ефекте из реда. Тест који директно мења модел позива [`settle()`](../../reference/navigator/testing.md#settle) пре провере.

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
