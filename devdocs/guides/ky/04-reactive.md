<!-- source: 6222934c4d1d -->
# Реактивдүү маанилер

Реактивдүү атрибут жөнөкөй атрибуттай көрүнөт, бирок аны ким окуганын эстеп калат. Аны өзгөртсөңүз, андан алынган нерселердин баары эскирет; аны тарткан виджеттер кайра тартылат. Мунун баары [`navkit.reactive`](../../reference/navkit/reactive.md) модулунда.

| Жарыялоо | Эмне |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | булак: сиз ыйгарган маани |
| [`computed`](../../reference/navkit/reactive.md#computed) | башкалардан алынган маани, алар өзгөргөндөн кийин окулганда кайра эсептелет |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *бир нусканын* туюнтманы ээрчиген реактивдүү атрибуту |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | киргизүүлөрү өзгөргөндөн кийин кайра иштетилүүчү кошумча эффект |

## `reactive` жана `computed`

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

Аларды `__dict__` бар каалаган объект алып жүрө алат; [`Widget`](../../reference/navkit/widget.md#widget) ичинде каалаган реактивдүү атрибуттун өзгөрүшү кайра тартууну сурайт. Өзгөрүлмө демейки маанини `factory=` менен бериңиз: `entries: list = reactive(factory=list)`.

**Жазуу аннотацияга каршы текшерилет.** `count: int = reactive(0)` `str` маанисин [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`) менен четке кагат. Текшерүүнү өткөрүп жиберүү үчүн `Any` деп аннотациялаңыз же такыр аннотацияламаңыз.

## Коллекцияларды алмаштыруу керек

Өзгөрүү атрибутка *башка* маани ыйгарылганда байкалат. Тизмени ордунда өзгөртүп, аны кайра ыйгаруу эч нерсени өзгөртпөйт.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Эсептелүүчү маани жаза албайт

Эсептелүүчү маани таза: аны каалаган учурда, атүгүл тартуунун ортосунда кайра иштетсе болот. Анын ичинен реактивдүү атрибутка маани ыйгаруу [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) өзгөчө кырдаалын чыгарат. Ал үчүн эффект колдонуңуз.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Байланыштыруулар

`obj.attr = bind(lambda obj: ...)` бир нусканын атрибутун туюнтманы ээрчитет. Туюнтма атрибутка ээлик кылган объектти алат; ал жалкоо иштейт жана ал окуган бир нерсе өзгөргөндө гана кайра иштейт. Белгилөөнүн касиет туюнтмалары дал ушуга компиляцияланат.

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

- **Жандуу байланыштыруунун үстүнөн маани ыйгаруу өзгөчө кырдаал чыгарат.** Адегенде `unbind()` чакырыңыз, же аны алмаштыруу үчүн башка `bind()` ыйгарыңыз.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound) жана [`peek()`](../../reference/navkit/reactive.md#peek) атрибутту сап менен эмес, анын класс атрибуту (`Widget.width`) менен атайт.
- Реактивдүү эмес атрибутка `bind()` жөн гана сакталат: эч нерсе ээрчибейт. Анын repr'и, `<unassigned binding ...>`, муну билдирип коёт.
- Виджеттин өзү башкарган касиети, мисалы, панелдин `path` касиети, байланыштырылбайт: ага колдонуучу жылган сайын маани ыйгарылат. Анын ордуна ага баштапкы маани бериңиз.

## Эффекттер

Эффект дароо бир жолу иштейт (ушинтип ал эмнени окуй турганын билет), анан ошол маанилердин каалаганы өзгөргөндөн кийин кайра иштейт. Ал **окуялар пакетинен кийин, тартуудан мурун** иштейт, эч качан иштеткичтин ортосунда эмес. Ал маани ыйгара алат, дискти агым аркылуу окуй алат же башка каалаган нерсени жасай алат.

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

Алып салынып, кайра коюлушу мүмкүн болгон ар кандай виджет үчүн **эффекттердин орду - `mounted()`**: [`remove()`](../../reference/navkit/widget.md#widgetremove) бүт бутактын эффекттерин жок кылат, ал эми кайра коюлган виджет кайрадан орнотулат. `effect()` туткасын кайтарат, анын `dispose()` методу эффектти эртерээк токтотот.

Эффекттин ичинде маанини ага көз каранды болбостон окуу үчүн [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) колдонуңуз, адатта эффект маани ыйгарайын деп жаткан атрибутту.

## Тиркемесиз тестирлөө

Цикл иштебесе, кезектеги эффекттерди эч нерсе иштетпейт. Моделди түздөн-түз өзгөрткөн тест текшерүүдөн мурун [`settle()`](../../reference/navigator/testing.md#settle) чакырат.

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
