<!-- source: 6222934c4d1d -->
# Ռեակտիվ արժեքներ

Ռեակտիվ ատրիբուտը սովորական ատրիբուտի տեսք ունի, բայց հիշում է, թե ով է այն կարդացել։ Փոխեք այն, և դրանից ածանցված ամեն ինչ հնանում է. այն նկարած վիջեթները վերանկարվում են։ Այս ամենը գտնվում է [`navkit.reactive`](../../reference/navkit/reactive.md)-ում։

| Հայտարարություն | Ինչ է այն |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | աղբյուր. արժեք, որը դուք վերագրում եք |
| [`computed`](../../reference/navkit/reactive.md#computed) | այլ արժեքներից ածանցված արժեք, որը վերահաշվարկվում է, երբ կարդացվում է դրանց փոխվելուց հետո |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *մեկ նմուշի* ռեակտիվ ատրիբուտ, որը հետևում է արտահայտությանը |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | կողմնակի էֆեկտ, որը կրկին գործարկվում է իր մուտքային արժեքների փոխվելուց հետո |

## `reactive` և `computed`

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

Դրանք կարող է կրել `__dict__` ունեցող ցանկացած օբյեկտ. [`Widget`](../../reference/navkit/widget.md#widget)-ի վրա ցանկացած ռեակտիվ ատրիբուտի փոփոխություն վերանկարում է խնդրում։ Փոփոխվող լռելյայն արժեքը տվեք `factory=`-ով. `entries: list = reactive(factory=list)`։

**Գրառումը ստուգվում է անոտացիայի համաձայն։** `count: int = reactive(0)`-ն մերժում է `str`-ը [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror)-ով (`TypeError`)։ Ստուգումը բաց թողնելու համար անոտացիան դարձրեք `Any` կամ ընդհանրապես մի՛ գրեք այն։

## Հավաքածուները պետք է փոխարինել

Փոփոխությունը նկատվում է, երբ ատրիբուտին վերագրվում է *այլ* արժեք։ Ցուցակը տեղում փոփոխելը և այն հետ վերագրելը ոչինչ չի փոխում։

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Հաշվարկվող արժեքը չի կարող գրել

Հաշվարկվող արժեքը մաքուր է. այն կարող է կրկին գործարկվել ցանկացած պահի, նույնիսկ նկարման կեսին։ Դրանից ռեակտիվ ատրիբուտին արժեք վերագրելը նետում է [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror)։ Դրա համար օգտագործեք էֆեկտ։

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Կապումներ

`obj.attr = bind(lambda obj: ...)`-ը մեկ նմուշի ատրիբուտը ստիպում է հետևել արտահայտությանը։ Արտահայտությունը ստանում է ատրիբուտի տեր օբյեկտը. այն աշխատում է ծույլ եղանակով և կրկին գործարկվում է միայն այն ժամանակ, երբ իր կարդացածից որևէ բան փոխվել է։ Ահա թե ինչի են կոմպիլացվում նշագրման հատկությունների արտահայտությունները։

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

- **Կենդանի կապման վրա արժեք վերագրելը բացառություն է նետում։** Նախ կանչեք `unbind()`, կամ այն փոխարինելու համար վերագրեք մեկ այլ `bind()`։
- [`unbind()`](../../reference/navkit/reactive.md#unbind)-ը, [`is_bound()`](../../reference/navkit/reactive.md#is_bound)-ը և [`peek()`](../../reference/navkit/reactive.md#peek)-ը ատրիբուտը նշում են դասի ատրիբուտով (`Widget.width`), ոչ թե տողով։
- Ռեակտիվ չհանդիսացող ատրիբուտի վրա `bind()`-ը պարզապես պահպանվում է. ոչինչ չի հետևում։ Դա մատնում է դրա repr-ը՝ `<unassigned binding ...>`։
- Վիջեթի հատկությունը, որով վիջեթն ինքն է շարժվում (օրինակ՝ վահանակի `path`-ը), չի կարող կապված լինել. դրան արժեք է վերագրվում, երբ օգտատերը տեղաշարժվում է։ Փոխարենը տվեք դրան սկզբնական արժեք։

## Էֆեկտներ

Էֆեկտն անմիջապես աշխատում է մեկ անգամ (այդպես է այն իմանում, թե ինչ է կարդում), հետո կրկին՝ այդ արժեքներից որևէ մեկի փոխվելուց հետո։ Այն աշխատում է **իրադարձությունների խմբաքանակից հետո, նկարումից առաջ**, երբեք՝ մշակիչի կեսին։ Այն կարող է արժեքներ վերագրել, կարդալ սկավառակը հոսքի միջոցով կամ անել ցանկացած այլ բան։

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

**Էֆեկտների տեղը `mounted()`-ն է** ցանկացած վիջեթի համար, որը կարող է հեռացվել և հետ դրվել. [`remove()`](../../reference/navkit/widget.md#widgetremove)-ը ոչնչացնում է ամբողջ ենթածառի էֆեկտները, իսկ հետ դրված վիջեթը կրկին մոնտաժվում է։ `effect()`-ը վերադարձնում է նկարագրիչ (handle), որի `dispose()`-ը այն կանգնեցնում է ավելի վաղ։

Էֆեկտի ներսում արժեքը առանց դրանից կախված դառնալու կարդալու համար օգտագործեք [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek), սովորաբար այն ատրիբուտի համար, որին էֆեկտը պատրաստվում է արժեք վերագրել։

## Թեստավորում առանց հավելվածի

Երբ ոչ մի ցիկլ չի աշխատում, հերթագրված էֆեկտները ոչ ոք չի գործարկում։ Մոդելը ուղղակիորեն փոխող թեստը ստուգելուց առաջ կանչում է [`settle()`](../../reference/navigator/testing.md#settle)։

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
