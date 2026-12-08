<!-- source: 5d5c54aadec6 -->
# Виџети од Python

Сè што прави јазикот за означување може да се направи во Python: означувањето само генерира Python. Оваа страница
гради, менува, врзува, наоѓа, фокусира и отстранува виџети во код, и ги заокружува правилата што гризат.

## Конструирање

Секој [`Widget`](../../reference/navkit/widget.md#widget) ги зема својата геометрија и `parent` како клучни зборови.
Компонентата го зема и секое својство што го декларира:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Секое дете што го гради означувањето на компонентата веќе постои по конструкторот: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Додавање и поставување

`parent.add(child)` (или `parent=` во конструкторот) прикачува виџет. Додаден на виџет што веќе е на екранот, тој
веднаш се распоредува и се монтира.

Обичен родител `Widget` ги распоредува своите деца во сопствената големина, освен ако некоја страна е **врзана**. За
сами да поставите дете, врзете го:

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

Децата на компонента од означување (`Dialog`, `Window`) го задржуваат она што им е дадено: компонентата никогаш не ги
распоредува своите деца.

## Сопствен виџет, извршен без екран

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

- Секој ракувач `on_*` е `async def`; синхрон ракувач се одбива кога се создава класата.
- Ракувачот враќа True кога го потрошил настанот.
- Реактивен атрибут запишан каде било повторно го исцртува сè што го читало.

## Менување својства

Доделете реактивен атрибут и сè што го чита го следи. Две работи се одбиваат или се пропуштаат:

- **Доделувањето врз живо врзување фрла исклучок.** Прво повикајте `unbind()`.
- **Колекцијата мора да се замени, а не да се измени на место**, за да се смета за променета:
  `w.items = [*w.items, "new"]`, никогаш `w.items.append("new")`.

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

`unbind()` го именува атрибутот според неговата декларација (`Widget.width`, `Label.text`), а не со низа.

**Попустливото** (yielding) врзување е основна вредност што обичното доделување ја заменува наместо да се одбие.
Преведените наслови од означувањето се врзани така, и затоа `dialog.ok.text = "~S~ave"` работи врз `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Изгледот на виџетот се пишува со `inline_style` или `merge_style()`; неговиот `style` е пресметан и не може да се
доделува.

## Ефектите припаѓаат во `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) извршува функција сега и повторно секогаш кога ќе се смени она
што го прочитала. Отстранувањето на виџетот ги отфрла неговите ефекти, па виџет што може да се отстрани и да се
врати (секој дијалог, секој прозорец) ги декларира во [`mounted()`](../../reference/navkit/widget.md#widgetmounted),
која се извршува при секое прикачување. Ослободете сè што е надвор од реактивниот граф (тајмер, процес) во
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

Надвор од циклус што работи, повикајте `settle()` од `navigator.testing` помеѓу промената и читањето на она што го
направил ефектот.

## Наоѓање виџети

Нема јазик за барања; дрвото се обични атрибути.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| За да стигнете до | Користете |
|---|---|
| дете од означувањето | неговиот `id` како атрибут: `dialog.ok`, `field.entry` |
| дрвото | `widget.children`, `widget.parent` |
| апликацијата | `widget.application` (None додека не е прикачен) |
| она што ја има тастатурата | `app.focused` |
| дијалогот или менито најгоре | `app.modal` |
| прозорците | `desktop.windows()`, `desktop.active_window` |
| контролите на дијалогот | `dialog.controls()` |

`Widget.name` е она што го совпаѓа селекторот `#name` во лист со стилови; тоа не е id.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) му ја дава тастатурата на виџетот и одговара дали можел да
ја прими: мора да има `can_focus`, да е видлив, да не е оневозможен, да е прикачен и да е внатре во дијалогот
најгоре, ако има таков. `app.focus_next()` и `app.focus_next(reverse=True)` се Tab и Shift+Tab.

**Поместете го фокусот во истиот повик што го менува она што се прикажува**, никогаш од ефект, кој се извршува дури
по целиот пакет настани:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Дијалогот или прозорецот кажува која контрола прва ја добива тастатурата со `first_focus`, во означувањето или како
клучен збор.

## Отстранување

`parent.remove(child)` го демонтира детето и сè под него, ги извршува нивните `unmounting()`, ги отфрла нивните
ефекти и го испушта фокусот ако бил внатре. Виџетот може подоцна повторно да се додаде.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Затворање прозорци и дијалози

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Никогаш не отстранувајте дијалог или прозорец од неговиот родител рачно: `close()` исто така му одговара на оној што
чека на него и го активира следниот прозорец.

## Стартување дијалози од ракувачи

Ракувач што чека на дијалог со await ја замрзнува програмата: го држи циклусот што би го исцртал дијалогот и би му
ги доставил тастерите. Стартувајте ја работата со `spawn` и вратете се:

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

`spawn` бара апликација што работи; фрла исклучок на виџет што не е прикачен на таква.
