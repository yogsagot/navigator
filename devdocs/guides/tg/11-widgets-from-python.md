<!-- source: 5d5c54aadec6 -->
# Виҷетҳо аз Python

Ҳар кореро, ки нишонагузорӣ мекунад, дар Python низ кардан мумкин аст: нишонагузорӣ танҳо коди Python тавлид мекунад.
Дар ин саҳифа виҷетҳо дар код сохта, тағйир дода, пайваст карда, ёфта, фокус дода ва хориҷ карда мешаванд ва
қоидаҳое, ки ба осонӣ вайрон мешаванд, ҷамъбаст карда мешаванд.

## Сохтан

Ҳар [`Widget`](../../reference/navkit/widget.md#widget) геометрия ва `parent`-и худро ҳамчун аргументҳои калидӣ
мегирад. Компонент инчунин ҳар хосиятеро, ки эълон мекунад, мегирад:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Ҳар фарзанде, ки нишонагузории компонент месозад, пас аз конструктор аллакай вуҷуд дорад: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Илова кардан ва ҷойгиркунӣ

`parent.add(child)` (ё `parent=` дар конструктор) виҷетро пайваст мекунад. Агар ба виҷете илова шавад, ки аллакай дар
экран аст, он фавран ҷойгир ва васл карда мешавад.

Падари оддии `Widget` фарзандони худро ба андозаи худ ҷойгир мекунад, магар ин ки як тараф **пайваст** бошад. Барои
худатон ҷойгир кардани фарзанд, онро пайваст кунед:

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

Фарзандони компоненти нишонагузорӣ (`Dialog`, `Window`) он чиро ки ба онҳо дода шудааст, нигоҳ медоранд: компонент
ҳеҷ гоҳ фарзандони худро ҷойгир намекунад.

## Виҷети худатон, ки бе экран (headless) иҷро мешавад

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

- Ҳар коркардкунандаи `on_*` `async def` аст; коркардкунандаи синхронӣ ҳангоми сохтани синф рад карда мешавад.
- Коркардкунанда True бармегардонад, вақте ки ҳодисаро истеъмол кардааст.
- Атрибути реактиве, ки дар ҳар ҷо навишта шавад, ҳар чиеро, ки онро хондааст, аз нав мекашад.

## Тағйир додани хосиятҳо

Ба атрибути реактивӣ қимат таъин кунед ва ҳар чи онро мехонад, пайравӣ мекунад. Ду чиз рад ё нодида гирифта
мешаванд:

- **Таъин кардани қимат болои пайвастани зинда истисно мебарорад.** Аввал онро бо `unbind()` ҷудо кунед.
- **Коллексия бояд иваз карда шавад, на тағйир дода шавад**, то тағйирёфта ҳисоб шавад: `w.items = [*w.items, "new"]`,
  ҳеҷ гоҳ `w.items.append("new")`.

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

`unbind()` атрибутро бо эълони он ном мебарад (`Widget.width`, `Label.text`), на бо сатр.

Пайвастани **гузаранда** (yielding) қимати пешфарзест, ки таъини оддӣ онро ба ҷои рад кардан иваз мекунад.
Сарлавҳаҳои тарҷумашудаи нишонагузорӣ ҳамин тавр пайваст мешаванд, бинобар ин `dialog.ok.text = "~S~ave"` болои
`text: "O~K~"` кор мекунад:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Намуди виҷет бо `inline_style` ё `merge_style()` муайян карда мешавад; `style`-и он ҳисобшаванда аст ва ба он қимат
таъин кардан мумкин нест.

## Эффектҳо дар `mounted()` ҷой доранд

[`effect`](../../reference/navkit/reactive.md#effect) функсияро ҳозир ва ҳар боре ки он чи хондааст тағйир ёбад, аз
нав иҷро мекунад. Хориҷ кардани виҷет эффектҳои онро бекор мекунад, бинобар ин виҷете, ки метавонад хориҷ ва баргардонда
шавад (ҳар равзанаи гуфтугӯ, ҳар тиреза), онҳоро дар [`mounted()`](../../reference/navkit/widget.md#widgetmounted)
эълон мекунад, ки ҳар бор ҳангоми пайваст шудан иҷро мешавад. Ҳар чизи берун аз графи реактивиро (таймер, раванд) дар
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) озод кунед.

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

Берун аз даври ҳодисаҳои иҷрошаванда, байни тағйир ва хондани натиҷаи эффект `settle()`-ро аз `navigator.testing`
даъват кунед.

## Ёфтани виҷетҳо

Забони дархост вуҷуд надорад; дарахт атрибутҳои оддист.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Барои расидан ба | Истифода баред |
|---|---|
| фарзанди нишонагузорӣ | `id`-и он ҳамчун атрибут: `dialog.ok`, `field.entry` |
| дарахт | `widget.children`, `widget.parent` |
| барнома | `widget.application` (то пайваст шудан None) |
| он чи клавиатураро дорад | `app.focused` |
| равзанаи гуфтугӯ ё менюи болоӣ | `app.modal` |
| тирезаҳо | `desktop.windows()`, `desktop.active_window` |
| унсурҳои идоракунии равзанаи гуфтугӯ | `dialog.controls()` |

`Widget.name` он аст, ки селектори `#name` дар ҷадвали услубҳо ба он мувофиқ меояд; он id нест.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) клавиатураро ба виҷет медиҳад ва ҷавоб медиҳад, ки оё
тавонист: виҷет бояд `can_focus` дошта бошад, намоён, на ғайрифаъол, пайвастшуда ва, агар равзанаи гуфтугӯ дар боло
бошад, дар дохили он бошад. `app.focus_next()` ва `app.focus_next(reverse=True)` ин Tab ва Shift+Tab мебошанд.

**Фокусро дар ҳамон даъвате ҷойиваз кунед, ки намоишро тағйир медиҳад**, ҳеҷ гоҳ аз эффект, ки танҳо пас аз тамоми
дастаи ҳодисаҳо иҷро мешавад:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Равзанаи гуфтугӯ ё тиреза бо `first_focus`, дар нишонагузорӣ ё ҳамчун аргументи калидӣ, мегӯяд, ки кадом унсури
идоракунӣ аввал клавиатураро мегирад.

## Хориҷ кардан

`parent.remove(child)` фарзанд ва ҳар чи дар зери онро ҷудо мекунад, `unmounting()`-и онҳоро иҷро мекунад, эффектҳои
онҳоро бекор мекунад ва агар фокус дар дохил бошад, онро мепартояд. Виҷетро баъдтар аз нав илова кардан мумкин аст.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Пӯшидани тирезаҳо ва равзанаҳои гуфтугӯ

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ҳеҷ гоҳ равзанаи гуфтугӯ ё тирезаро дастӣ аз падараш хориҷ накунед: `close()` инчунин ба касе, ки интизори он аст,
ҷавоб медиҳад ва тирезаи навбатиро фаъол мекунад.

## Оғоз кардани равзанаҳои гуфтугӯ аз коркардкунандаҳо

Коркардкунандае, ки интизори равзанаи гуфтугӯ мешавад (await), барномаро ях мекунонад: он даври ҳодисаҳоеро банд
медорад, ки бояд равзанаи гуфтугӯро кашад ва тугмаҳои онро расонад. Корро бо `spawn` оғоз кунед ва баргардед:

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

`spawn` барномаи иҷрошавандаро талаб мекунад; дар виҷете, ки ба барнома пайваст нест, истисно мебарорад.
