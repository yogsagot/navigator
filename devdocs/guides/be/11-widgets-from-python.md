<!-- source: 5d5c54aadec6 -->
# Віджэты з Python

Усё, што робіць разметка, можна зрабіць на Python: разметка толькі генеруе Python. На гэтай старонцы віджэты
ствараюцца, змяняюцца, прывязваюцца, шукаюцца, атрымліваюць фокус і выдаляюцца ў кодзе, а таксама разбіраюцца
правілы, на якіх лёгка спатыкнуцца.

## Стварэнне

Кожны [`Widget`](../../reference/navkit/widget.md#widget) прымае сваю геаметрыю і `parent` як іменаваныя аргументы.
Кампанент прымае таксама кожную ўласцівасць, якую ён аб’яўляе:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Кожны даччыны элемент, які будуе разметка кампанента, ужо існуе пасля канструктара: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Даданне і размяшчэнне

`parent.add(child)` (або `parent=` у канструктары) далучае віджэт. Калі віджэт дададзены да віджэта, які ўжо на
экране, ён адразу кампануецца і мантуецца.

Звычайны бацькоўскі `Widget` раскладвае свае даччыныя элементы па ўсім сваім памеры, калі толькі бок не
**прывязаны**. Каб размясціць даччыны элемент самому, прывяжыце яго:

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

Даччыныя элементы кампанента з разметкі (`Dialog`, `Window`) захоўваюць тое, што ім дадзена: кампанент ніколі не
раскладвае свае даччыныя элементы.

## Уласны віджэт, запушчаны без экрана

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

- Кожны апрацоўшчык `on_*` — `async def`; сінхронны адхіляецца пры стварэнні класа.
- Апрацоўшчык вяртае True, калі ён спажыў падзею.
- Рэактыўны атрыбут, запісаны дзе заўгодна, перамалёўвае ўсё, што яго чытала.

## Змена ўласцівасцей

Прысвойце рэактыўны атрыбут, і ўсё, што яго чытае, рушыць следам. Дзве рэчы адхіляюцца або праходзяць незаўважанымі:

- **Прысвойванне па-над жывой прывязкай выклікае выключэнне.** Спачатку зрабіце `unbind()`.
- **Калекцыю трэба замяніць, а не змяніць на месцы**, каб яна лічылася змененай: `w.items = [*w.items, "new"]`,
  ніколі не `w.items.append("new")`.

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

`unbind()` называе атрыбут па яго аб’яве (`Widget.width`, `Label.text`), а не радком.

**Саступлівая** (yielding) прывязка — гэта значэнне па змаўчанні, якое звычайнае прысвойванне замяняе, а не
адхіляецца. Перакладзеныя подпісы разметкі прывязаныя менавіта так, таму `dialog.ok.text = "~S~ave"` працуе па-над
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Выгляд віджэта задаецца праз `inline_style` або `merge_style()`; яго `style` — вылічальнае значэнне, і прысвоіць яго
нельга.

## Эфекты месцяцца ў `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) выконвае функцыю зараз і зноў кожны раз, калі змяняецца тое,
што яна прачытала. Выдаленне віджэта ліквідуе яго эфекты, таму віджэт, які можна выдаліць і вярнуць назад (кожны
дыялог, кожнае акно), аб’яўляе іх у [`mounted()`](../../reference/navkit/widget.md#widgetmounted), які выконваецца
пры кожным далучэнні. Вызваляйце ўсё, што знаходзіцца па-за рэактыўным графам (таймер, працэс), у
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

Па-за запушчаным цыклам выклікайце `settle()` з `navigator.testing` паміж зменай і чытаннем таго, што зрабіў эфект.

## Пошук віджэтаў

Мовы запытаў няма; дрэва — гэта звычайныя атрыбуты.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Каб дабрацца да | Выкарыстоўвайце |
|---|---|
| даччынага элемента з разметкі | яго `id` як атрыбут: `dialog.ok`, `field.entry` |
| дрэва | `widget.children`, `widget.parent` |
| праграмы | `widget.application` (None, пакуль віджэт не далучаны) |
| таго, у каго клавіятура | `app.focused` |
| дыялога або меню наверсе | `app.modal` |
| вокнаў | `desktop.windows()`, `desktop.active_window` |
| элементаў кіравання дыялога | `dialog.controls()` |

`Widget.name` — гэта тое, з чым супадае селектар `#name` у табліцы стыляў; гэта не id.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) перадае віджэту клавіятуру і адказвае, ці атрымалася:
віджэт павінен мець `can_focus`, быць бачным, не адключаным, далучаным і знаходзіцца ўнутры дыялога наверсе, калі
такі ёсць. `app.focus_next()` і `app.focus_next(reverse=True)` — гэта Tab і Shift+Tab.

**Перамяшчайце фокус у тым самым выкліку, які змяняе паказанае**, ніколі не з эфекту, які выконваецца толькі пасля
ўсяго пакета падзей:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Дыялог або акно паказвае, які элемент кіравання атрымлівае клавіятуру першым, праз `first_focus` — у разметцы або
як іменаваны аргумент.

## Выдаленне

`parent.remove(child)` адмантоўвае даччыны элемент і ўсё пад ім, выконвае іх `unmounting()`, ліквідуе іх эфекты і
здымае фокус, калі ён быў унутры. Віджэт можна пазней дадаць зноў.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Закрыццё вокнаў і дыялогаў

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ніколі не выдаляйце дыялог або акно з бацькоўскага элемента ўручную: `close()` таксама адказвае таму, хто яго чакае,
і актывуе наступнае акно.

## Запуск дыялогаў з апрацоўшчыкаў

Апрацоўшчык, які чакае дыялог, замарожвае праграму: ён трымае цыкл, які маляваў бы дыялог і дастаўляў бы яму
клавішы. Запусціце працу праз `spawn` і вярніцеся:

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

`spawn` патрабуе запушчанай праграмы; ён выклікае выключэнне на віджэце, які да яе не далучаны.
