<!-- source: 6222934c4d1d -->
# Рэактыўныя значэнні

Рэактыўны атрыбут выглядае як звычайны атрыбут, але памятае, хто яго чытаў. Змяніце яго, і ўсё, што з яго
выводзіцца, састарэе; віджэты, якія яго малявалі, перамалююцца. Усё гэта знаходзіцца ў
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Аб'ява | Што гэта |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | крыніца: значэнне, якое вы прысвойваеце |
| [`computed`](../../reference/navkit/reactive.md#computed) | значэнне, выведзенае з іншых; пералічваецца пры чытанні пасля таго, як яны змяніліся |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | рэактыўны атрыбут *аднаго экзэмпляра*, які ідзе за выразам |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | пабочны эфект, які перазапускаецца пасля змены яго ўваходных значэнняў |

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

Іх можа мець любы аб'ект з `__dict__`; у [`Widget`](../../reference/navkit/widget.md#widget) змена любога
рэактыўнага атрыбута просіць перамалёўкі. Змяняльнае значэнне па змаўчанні задавайце праз `factory=`:
`entries: list = reactive(factory=list)`.

**Запіс правяраецца па анатацыі.** `count: int = reactive(0)` адхіляе `str` з
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (гэта `TypeError`). Каб прапусціць
праверку, анатуйце як `Any` або не анатуйце зусім.

## Калекцыі трэба замяняць

Змена заўважаецца, калі атрыбуту прысвойваецца *іншае* значэнне. Калі змяніць спіс на месцы і прысвоіць яго назад,
нічога не зменіцца.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Вылічальнае значэнне не можа запісваць

Вылічальнае значэнне чыстае: яго могуць перазапусціць у любы момант, нават пасярод малявання. Прысваенне
рэактыўнага атрыбута з яго выклікае [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Для гэтага
выкарыстоўвайце эфект.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Прывязкі

`obj.attr = bind(lambda obj: ...)` прымушае атрыбут аднаго экзэмпляра ісці за выразам. Выраз атрымлівае аб'ект, які
валодае атрыбутам; ён выконваецца ляніва і перазапускаецца толькі тады, калі змянілася нешта, што ён чытаў. Менавіта
ў гэта кампілююцца выразы ўласцівасцей у разметцы.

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

- **Прысваенне значэння па-над жывой прывязкай выклікае выключэнне.** Спачатку `unbind()`, або прысвойце іншы
  `bind()`, каб замяніць яе.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  і [`peek()`](../../reference/navkit/reactive.md#peek) называюць атрыбут праз яго атрыбут класа (`Widget.width`), а
  не радком.
- `bind()` на атрыбуце, які не з'яўляецца рэактыўным, проста захоўваецца: нічога за ім не ідзе. Гэта выдае яго repr,
  `<unassigned binding ...>`.
- Уласцівасць віджэта, па якой ён сам перамяшчаецца, напрыклад `path` панэлі, нельга прывязаць: яна прысвойваецца
  па меры таго, як рухаецца карыстальнік. Замест гэтага дайце ёй пачатковае значэнне.

## Эфекты

Эфект выконваецца адзін раз адразу (так ён даведваецца, што чытае), а потым зноў пасля змены любога з гэтых
значэнняў. Ён выконваецца **пасля пакета падзей, перад маляваннем**, ніколі пасярод апрацоўшчыка. Ён можа
прысвойваць, чытаць дыск праз паток і рабіць што заўгодна іншае.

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

**Эфекты належаць `mounted()`** для любога віджэта, які можна выдаліць і вярнуць:
[`remove()`](../../reference/navkit/widget.md#widgetremove) знішчае эфекты ўсяго паддрэва, а вернуты віджэт
мантуецца зноў. `effect()` вяртае дэскрыптар, `dispose()` якога спыняе эфект раней.

Выкарыстоўвайце [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), каб прачытаць значэнне ўнутры
эфекту, не залежачы ад яго, -- звычайна гэта атрыбут, які эфект збіраецца прысвоіць.

## Тэставанне без праграмы

Калі цыкл не працуе, ніхто не выконвае эфекты з чаргі. Тэст, які змяняе мадэль напрамую, выклікае
[`settle()`](../../reference/navigator/testing.md#settle) перад праверкай.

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
