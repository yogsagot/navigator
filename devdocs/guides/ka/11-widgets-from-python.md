<!-- source: 5d5c54aadec6 -->
# ვიჯეტები Python-იდან

ყველაფერი, რასაც მარკირება აკეთებს, Python-შიც შეიძლება: მარკირება მხოლოდ Python-ის კოდს აგენერირებს. ამ გვერდზე
ვიჯეტებს კოდში ვაგებთ, ვცვლით, ვაბამთ, ვპოულობთ, ფოკუსს ვაძლევთ და ვხსნით, და ბოლოს მოყვანილია წესები, რომლებიც
ყველაზე ხშირად გვაწუხებს.

## აგება

ყოველი [`Widget`](../../reference/navkit/widget.md#widget) თავის გეომეტრიას და `parent` პარამეტრს საკვანძო სიტყვებად
იღებს. კომპონენტი ასევე იღებს თავის მიერ გამოცხადებულ ყოველ თვისებას:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

ყოველი შვილი, რომელსაც კომპონენტის მარკირება აგებს, კონსტრუქტორის შემდეგ უკვე არსებობს: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## დამატება და განთავსება

`parent.add(child)` (ან `parent=` კონსტრუქტორში) ვიჯეტს მიამაგრებს. თუ ის უკვე ეკრანზე მყოფ ვიჯეტს ემატება, მაშინვე
განლაგდება და მიმაგრდება.

ჩვეულებრივი მშობელი `Widget` თავის შვილებს საკუთარ ზომაში განალაგებს, თუ რომელიმე მხარე **მიბმული** არ არის.
შვილის თავად განსათავსებლად, მიაბით იგი:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

მარკირების კომპონენტის (`Dialog`, `Window`) შვილები ინარჩუნებენ იმას, რაც მიეცათ: კომპონენტი თავის შვილებს არასოდეს
განალაგებს.

## საკუთარი ვიჯეტი, ეკრანის გარეშე (headless) გაშვებული

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- ყოველი `on_*` დამმუშავებელი არის `async def`; სინქრონული უარყოფილია კლასის შექმნისას.
- დამმუშავებელი აბრუნებს მნიშვნელობას True, როცა მოვლენა მოიხმარა.
- სადმე ჩაწერილი რეაქტიული ატრიბუტი ხელახლა ხატავს ყველაფერს, რაც მას კითხულობდა.

## თვისებების შეცვლა

მიანიჭეთ მნიშვნელობა რეაქტიულ ატრიბუტს და ყველაფერი, რაც მას კითხულობს, მას მიჰყვება. ორი რამ უარყოფილია ან
შეუმჩნეველი რჩება:

- **ცოცხალ მიბმაზე მინიჭება გამონაკლისს აგდებს.** ჯერ გამოიძახეთ `unbind()`.
- **კოლექცია უნდა შეიცვალოს ახლით და არა მუტირდეს**, რომ შეცვლილად ჩაითვალოს: `w.items = [*w.items, "new"]`,
  არასოდეს `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` ატრიბუტს მისი გამოცხადებით ასახელებს (`Widget.width`, `Label.text`) და არა სტრიქონით.

**დამთმობი** (yielding) მიბმა ნაგულისხმევი მნიშვნელობაა, რომელსაც ჩვეულებრივი მინიჭება ცვლის და არ უარყოფს.
მარკირების თარგმნილი წარწერები ასე არის მიბმული, ამიტომაც მუშაობს `dialog.ok.text = "~S~ave"` ხაზის `text: "O~K~"`
თავზე:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

ვიჯეტის იერსახე იწერება თვისებით `inline_style` ან მეთოდით `merge_style()`; მისი `style` გამოთვლადია და მასზე
მინიჭება შეუძლებელია.

## ეფექტების ადგილი — მეთოდი `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) ფუნქციას ახლა უშვებს და შემდეგ ყოველ ჯერზე, როცა იცვლება ის,
რაც მან წაიკითხა. ვიჯეტის მოხსნა მის ეფექტებს აუქმებს, ამიტომ ვიჯეტი, რომლის მოხსნა და უკან დაბრუნება შეიძლება
(ყოველი დიალოგი, ყოველი ფანჯარა), მათ აცხადებს მეთოდში [`mounted()`](../../reference/navkit/widget.md#widgetmounted),
რომელიც ყოველ მიმაგრებაზე ეშვება. ყველაფერი, რაც რეაქტიული გრაფის გარეთაა (ტაიმერი, პროცესი), გაათავისუფლეთ მეთოდში
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

გაშვებული ციკლის გარეთ ცვლილებასა და ეფექტის შედეგის წაკითხვას შორის გამოიძახეთ `settle()` მოდულიდან
`navigator.testing`.

## ვიჯეტების პოვნა

მოთხოვნების ენა არ არსებობს; ხე ჩვეულებრივი ატრიბუტებია.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| რას მივწვდეთ | რა გამოვიყენოთ |
|---|---|
| მარკირების შვილს | მისი `id` ატრიბუტად: `dialog.ok`, `field.entry` |
| ხეს | `widget.children`, `widget.parent` |
| აპლიკაციას | `widget.application` (None, სანამ მიმაგრებული არ არის) |
| იმას, ვისაც კლავიატურა უჭირავს | `app.focused` |
| ზემოთ მყოფ დიალოგს ან მენიუს | `app.modal` |
| ფანჯრებს | `desktop.windows()`, `desktop.active_window` |
| დიალოგის მართვის ელემენტებს | `dialog.controls()` |

`Widget.name` არის ის, რასაც სტილების ცხრილში სელექტორი `#name` ემთხვევა; ეს id არ არის.

## ფოკუსი

[`focus()`](../../reference/navkit/widget.md#widgetfocus) ვიჯეტს კლავიატურას აძლევს და პასუხობს, შეძლო თუ არა: მას
უნდა ჰქონდეს `can_focus`, უნდა იყოს ხილული, არა გამორთული, მიმაგრებული და, თუ ზემოთ დიალოგია, მის შიგნით.
`app.focus_next()` და `app.focus_next(reverse=True)` არის Tab და Shift+Tab.

**ფოკუსი გადაიტანეთ იმავე გამოძახებაში, რომელიც ცვლის ნაჩვენებს**, არასოდეს ეფექტიდან, რომელიც მხოლოდ მოვლენების
მთელი პაკეტის შემდეგ ეშვება:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

დიალოგი ან ფანჯარა ამბობს, რომელი მართვის ელემენტი იღებს კლავიატურას პირველი, თვისებით `first_focus`, მარკირებაში
ან საკვანძო სიტყვად.

## მოხსნა

`parent.remove(child)` ხსნის შვილს და ყველაფერს მის ქვეშ, უშვებს მათ `unmounting()` მეთოდებს, აუქმებს მათ ეფექტებს
და ფოკუსს აგდებს, თუ ის შიგნით იყო. ვიჯეტის მოგვიანებით ხელახლა დამატება შეიძლება.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## ფანჯრებისა და დიალოგების დახურვა

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

არასოდეს მოხსნათ დიალოგი ან ფანჯარა მშობლიდან ხელით: `close()` ასევე პასუხობს იმას, ვინც მას ელოდება, და
შემდეგ ფანჯარას ააქტიურებს.

## დიალოგების გაშვება დამმუშავებლებიდან

დამმუშავებელი, რომელიც დიალოგს ელოდება (await), პროგრამას ყინავს: მას უჭირავს ციკლი, რომელიც დიალოგს დახატავდა და
მის ღილაკებს მიაწვდიდა. სამუშაო დაიწყეთ მეთოდით `spawn` და დაბრუნდით:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` გაშვებულ აპლიკაციას საჭიროებს; ვიჯეტზე, რომელიც აპლიკაციაზე მიმაგრებული არ არის, ის გამონაკლისს აგდებს.
