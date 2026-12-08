<!-- source: 6222934c4d1d -->
# Қиматҳои реактивӣ

Атрибути реактивӣ ба атрибути оддӣ монанд аст, вале дар хотир дорад, ки кӣ онро хондааст. Онро тағйир диҳед, ва ҳама
чизе, ки аз он гирифта шудааст, кӯҳна мешавад; виҷетҳое, ки онро кашида буданд, аз нав кашида мешаванд. Ҳамаи ин дар
[`navkit.reactive`](../../reference/navkit/reactive.md) ҷой дорад.

| Эълон | Чист |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | манбаъ: қимате, ки шумо таъин мекунед |
| [`computed`](../../reference/navkit/reactive.md#computed) | қимате, ки аз дигарон гирифта мешавад ва ҳангоми хондан пас аз тағйири онҳо аз нав ҳисоб мешавад |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | атрибути реактивии *як намуна*, ки ифодаеро пайравӣ мекунад |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | таъсири иловагӣ, ки пас аз тағйири вурудоташ аз нав иҷро мешавад |

## `reactive` ва `computed`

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

Ҳар объекте, ки `__dict__` дорад, метавонад онҳоро дошта бошад; дар [`Widget`](../../reference/navkit/widget.md#widget)
тағйири ҳар атрибути реактивӣ аз нав кашиданро талаб мекунад. Қимати пешфарзи тағйирёбандаро бо `factory=` диҳед:
`entries: list = reactive(factory=list)`.

**Навиштан бо эзоҳи навъ (annotation) санҷида мешавад.** `count: int = reactive(0)` `str`-ро бо
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (як `TypeError`) рад мекунад. Барои
гузаштан аз санҷиш онро ҳамчун `Any` эзоҳ диҳед ё тамоман эзоҳ надиҳед.

## Маҷмӯаҳо бояд иваз карда шаванд

Тағйир вақте пай бурда мешавад, ки ба атрибут қимати *дигар* таъин шавад. Тағйир додани рӯйхат дар ҷояш ва баргардонда
таъин кардани он ҳеҷ чизро тағйир намедиҳад.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Қимати ҳисобшаванда наметавонад нависад

Қимати ҳисобшаванда соф аст: он метавонад дар ҳар лаҳза, ҳатто дар миёнаи кашидан, аз нав иҷро шавад. Таъин кардани
атрибути реактивӣ аз он [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) мебарорад. Барои ин
эффектро истифода баред.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Пайвастанҳо

`obj.attr = bind(lambda obj: ...)` атрибути як намунаро водор мекунад, ки ифодаеро пайравӣ кунад. Ифода объекти
соҳиби атрибутро мегирад; он танбалона (lazily) иҷро мешавад ва танҳо вақте аз нав иҷро мешавад, ки чизе, ки онро
хондааст, тағйир ёфта бошад. Ифодаҳои хосиятҳо дар нишонагузорӣ маҳз ба ҳамин тарҷума мешаванд.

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

- **Таъин кардани қимат болои пайвастани зинда истисно мебарорад.** Аввал `unbind()` кунед ё барои ивази он
  `bind()`-и дигар таъин кунед.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ва [`peek()`](../../reference/navkit/reactive.md#peek) атрибутро бо атрибути синфаш (`Widget.width`) ном мебаранд,
  на бо сатр.
- `bind()` барои атрибуте, ки реактивӣ нест, танҳо нигоҳ дошта мешавад: ҳеҷ чиз пайравӣ намекунад. Repr-и он,
  `<unassigned binding ...>`, инро ошкор мекунад.
- Хосияти виҷетро, ки худи виҷет бо он ҳаракат мекунад, масалан `path`-и панел, пайвастан мумкин нест: он ҳангоми
  ҳаракати корбар таъин карда мешавад. Ба ҷои ин ба он қимати ибтидоӣ диҳед.

## Эффектҳо

Эффект як бор фавран иҷро мешавад (ҳамин тавр мефаҳмад, ки чиро мехонад), баъд пас аз тағйири ҳар яке аз он қиматҳо
боз иҷро мешавад. Он **пас аз дастаи ҳодисаҳо, пеш аз кашидан** иҷро мешавад, ҳеҷ гоҳ дар миёнаи коркардкунанда. Он
метавонад таъин кунад, дискро тавассути ришта хонад ё ҳар кори дигар кунад.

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

**Эффектҳо ба `mounted()` тааллуқ доранд** барои ҳар виҷете, ки метавонад хориҷ ва баргардонда шавад:
[`remove()`](../../reference/navkit/widget.md#widgetremove) эффектҳои тамоми зердарахтро нест мекунад ва виҷети
баргардондашуда аз нав васл мешавад. `effect()` дастакеро бармегардонад, ки `dispose()`-и он онро пештар қатъ мекунад.

Барои хондани қимат дар дохили эффект бе вобаста шудан ба он
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek)-ро истифода баред, одатан атрибуте, ки эффект
ҳоло таъин карданӣ аст.

## Санҷиш бе барнома

Вақте ки давр иҷро намешавад, ҳеҷ чиз эффектҳои дар навбатбударо иҷро намекунад. Санҷише, ки моделро бевосита
тағйир медиҳад, пеш аз тасдиқ кардан [`settle()`](../../reference/navigator/testing.md#settle)-ро даъват мекунад.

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
