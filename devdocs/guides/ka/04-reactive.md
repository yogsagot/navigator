<!-- source: 6222934c4d1d -->
# რეაქტიული მნიშვნელობები

რეაქტიული ატრიბუტი ჩვეულებრივ ატრიბუტს ჰგავს, მაგრამ ახსოვს, ვინ წაიკითხა იგი. შეცვალეთ იგი და ყველაფერი, რაც
მისგან არის მიღებული, მოძველდება; ვიჯეტები, რომლებმაც იგი დახატეს, ხელახლა იხატება. ეს ყველაფერი მოდულშია
[`navkit.reactive`](../../reference/navkit/reactive.md).

| გამოცხადება | რა არის |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | წყარო: მნიშვნელობა, რომელსაც თქვენ ანიჭებთ |
| [`computed`](../../reference/navkit/reactive.md#computed) | სხვებისგან მიღებული მნიშვნელობა, რომელიც ხელახლა გამოითვლება, თუ მათი ცვლილების შემდეგ წაიკითხება |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *ერთი ეგზემპლარის* რეაქტიული ატრიბუტი, რომელიც გამოსახულებას მიჰყვება |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | გვერდითი ეფექტი, რომელიც ხელახლა სრულდება მისი შემავალი მნიშვნელობების ცვლილების შემდეგ |

## `reactive` და `computed`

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

მათი ტარება შეუძლია ნებისმიერ ობიექტს, რომელსაც აქვს `__dict__`; ვიჯეტზე ([`Widget`](../../reference/navkit/widget.md#widget))
ნებისმიერი რეაქტიული ატრიბუტის ცვლილება ხელახლა დახატვას ითხოვს. ცვალებადი ნაგულისხმევი მნიშვნელობა მიეცით
არგუმენტით `factory=`: `entries: list = reactive(factory=list)`.

**ჩაწერა ანოტაციის მიხედვით მოწმდება.** `count: int = reactive(0)` უარყოფს `str` მნიშვნელობას გამონაკლისით
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (ეს ასევე `TypeError` არის). შემოწმების
გამოსატოვებლად ანოტაცია მიუთითეთ როგორც `Any`, ან საერთოდ ნუ მიუთითებთ.

## კოლექციები უნდა ჩანაცვლდეს

ცვლილება შეინიშნება, როცა ატრიბუტს *სხვა* მნიშვნელობა ენიჭება. სიის ადგილზე შეცვლა და მისი უკან მინიჭება
არაფერს ცვლის.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## გამოთვლად მნიშვნელობას ჩაწერა არ შეუძლია

გამოთვლადი მნიშვნელობა სუფთაა: იგი ნებისმიერ მომენტში შეიძლება ხელახლა შესრულდეს, დახატვის შუაშიც კი. მის
შიგნიდან რეაქტიული ატრიბუტისთვის მნიშვნელობის მინიჭება აგდებს გამონაკლისს
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). ამისთვის ეფექტი გამოიყენეთ.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## მიბმები

`obj.attr = bind(lambda obj: ...)` ერთი ეგზემპლარის ატრიბუტს გამოსახულებას აყოლებს. გამოსახულება იღებს ობიექტს,
რომელსაც ატრიბუტი ეკუთვნის; იგი ზარმაცად სრულდება და ხელახლა მხოლოდ მაშინ, როცა მის მიერ წაკითხული რამე შეიცვალა.
სწორედ ამად კომპილირდება მარკირების თვისებების გამოსახულებები.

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

- **ცოცხალ მიბმაზე მნიშვნელობის მინიჭება გამონაკლისს აგდებს.** ჯერ გამოიძახეთ `unbind()`, ან ჩასანაცვლებლად
  მიანიჭეთ სხვა `bind()`.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  და [`peek()`](../../reference/navkit/reactive.md#peek) ატრიბუტს ასახელებენ მისი კლასის ატრიბუტით
  (`Widget.width`) და არა სტრიქონით.
- `bind()` ატრიბუტზე, რომელიც რეაქტიული არ არის, უბრალოდ ინახება: არაფერი მიჰყვება. ამას მისი repr,
  `<unassigned binding ...>`, ამჟღავნებს.
- ვიჯეტის თვისება, რომლითაც თავად ვიჯეტი ნავიგაციას ახორციელებს, მაგალითად პანელის `path`, ვერ მიებმება: მას
  მნიშვნელობა ენიჭება მომხმარებლის გადაადგილებისას. ამის ნაცვლად მიეცით მას საწყისი მნიშვნელობა.

## ეფექტები

ეფექტი ერთხელ მაშინვე სრულდება (ასე იგებს, რას კითხულობს), შემდეგ კი ხელახლა იმ მნიშვნელობებიდან რომელიმეს
ცვლილების შემდეგ. იგი სრულდება **მოვლენების პაკეტის შემდეგ, დახატვამდე**, არასოდეს დამმუშავებლის შუაში. მას
შეუძლია მნიშვნელობების მინიჭება, დისკის წაკითხვა ნაკადის გავლით ან სხვა ნებისმიერი რამ.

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

**ეფექტების ადგილი მეთოდშია `mounted()`** ნებისმიერი ვიჯეტისთვის, რომელიც შეიძლება მოიხსნას და უკან დაბრუნდეს:
[`remove()`](../../reference/navkit/widget.md#widgetremove) მთელი ქვეხის ეფექტებს ათავისუფლებს, ხოლო უკან
დაბრუნებული ვიჯეტი ხელახლა მიმაგრდება. `effect()` აბრუნებს სახელურს, რომლის `dispose()` მას უფრო ადრე აჩერებს.

[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) გამოიყენეთ ეფექტის შიგნით მნიშვნელობის
წასაკითხად ისე, რომ ეფექტი მასზე არ იყოს დამოკიდებული; ჩვეულებრივ ეს ის ატრიბუტია, რომელსაც ეფექტი მნიშვნელობას
ახლა მიანიჭებს.

## ტესტირება აპლიკაციის გარეშე

როცა ციკლი არ მუშაობს, რიგში მდგარ ეფექტებს არავინ ასრულებს. ტესტი, რომელიც მოდელს პირდაპირ ცვლის, შემოწმებამდე
იძახებს ფუნქციას [`settle()`](../../reference/navigator/testing.md#settle).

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
