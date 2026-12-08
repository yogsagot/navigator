<!-- source: 6222934c4d1d -->
# Реактивті мәндер

Реактивті атрибут кәдімгі атрибут сияқты көрінеді, бірақ оны кім оқығанын есте сақтайды. Оны өзгертсеңіз, одан
туындаған нәрсенің бәрі ескіреді; оны сызған виджеттер қайта сызылады. Мұның бәрі
[`navkit.reactive`](../../reference/navkit/reactive.md) модулінде.

| Жариялау | Бұл не |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | дереккөз: сіз беретін мән |
| [`computed`](../../reference/navkit/reactive.md#computed) | басқалардан туындайтын мән, олар өзгергеннен кейін оқылғанда қайта есептеледі |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | өрнекке еретін, *бір дананың* реактивті атрибуты |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | кіріс мәндері өзгергеннен кейін қайта орындалатын жанама әсер |

## `reactive` және `computed`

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

`__dict__` бар кез келген объект оларды ұстай алады; [`Widget`](../../reference/navkit/widget.md#widget)
виджетінде кез келген реактивті атрибуттың өзгеруі қайта сызуды сұрайды. Өзгермелі әдепкі мәнді `factory=` арқылы
беріңіз: `entries: list = reactive(factory=list)`.

**Жазу аннотацияға сәйкестігі бойынша тексеріледі.** `count: int = reactive(0)` `str` мәнін
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`) арқылы қабылдамайды.
Тексеруді өткізіп жіберу үшін `Any` деп аннотациялаңыз немесе мүлде аннотацияламаңыз.

## Коллекцияларды ауыстыру керек

Өзгеріс атрибутқа *басқа* мән берілгенде ғана байқалады. Тізімді орнында өзгертіп, оны қайта беру ештеңені
өзгертпейді.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Есептелетін мән жаза алмайды

Есептелетін мән таза: ол кез келген сәтте, тіпті сызудың ортасында да қайта орындалуы мүмкін. Оның ішінен реактивті
атрибутқа мән беру [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) лақтырады. Ол үшін эффектіні
пайдаланыңыз.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Байлаулар

`obj.attr = bind(lambda obj: ...)` бір дананың атрибутын өрнекке ергізеді. Өрнек атрибуттың иесі болып табылатын
объектіні алады; ол жалқау орындалады және өзі оқыған нәрсенің бірі өзгергенде ғана қайта орындалады. Белгілеу
тіліндегі қасиет өрнектері дәл осыған компиляцияланады.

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

- **Тірі байлаудың үстінен мән беру ерекше жағдай лақтырады.** Алдымен `unbind()` шақырыңыз немесе оны ауыстыру үшін
  басқа `bind()` беріңіз.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  және [`peek()`](../../reference/navkit/reactive.md#peek) атрибутты жол арқылы емес, оның класс атрибуты арқылы
  (`Widget.width`) атайды.
- Реактивті емес атрибутқа берілген `bind()` жай ғана сақталады: ештеңе ерген жоқ. Оның repr мәні,
  `<unassigned binding ...>`, мұны аңғартады.
- Виджеттің өзі басқаратын қасиетін, мысалы панельдің `path` қасиетін, байлауға болмайды: пайдаланушы жылжыған
  сайын оған мән беріледі. Оның орнына оған бастапқы мән беріңіз.

## Эффектілер

Эффект бірден бір рет орындалады (не оқитынын осылай біледі), содан кейін сол мәндердің кез келгені өзгерген сайын
қайта орындалады. Ол **оқиғалар топтамасынан кейін, сызудың алдында** орындалады, ешқашан өңдеуіштің ортасында емес.
Ол мән бере алады, дискіні ағын арқылы оқи алады немесе басқа кез келген нәрсе істей алады.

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

**Эффектілер `mounted()` ішінде болуы тиіс**, алып тасталып, қайта қойылуы мүмкін кез келген виджет үшін:
[`remove()`](../../reference/navkit/widget.md#widgetremove) бүкіл ішкі ағаштың эффектілерін жояды, ал қайта
қойылған виджет қайтадан монтаждалады. `effect()` дескриптор қайтарады, оның `dispose()` әдісі эффектіні ертерек
тоқтатады.

Эффектінің ішінде мәнге тәуелді болмай оны оқу үшін
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) пайдаланыңыз, әдетте бұл эффект мән бергелі
тұрған атрибут.

## Қолданбасыз тестілеу

Цикл жұмыс істемесе, кезекке қойылған эффектілерді ешкім орындамайды. Модельді тікелей өзгертетін тест тексеруден
бұрын [`settle()`](../../reference/navigator/testing.md#settle) шақырады.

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
