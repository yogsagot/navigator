<!-- source: 5d5c54aadec6 -->
# Виџети из Python-а

Све што ради означавање може се урадити у Python-у: означавање само генерише Python. Ова страница у коду гради,
мења, везује, налази, фокусира и уклања виџете, и завршава се правилима на која се најлакше саплете.

## Прављење

Сваки [`Widget`](../../reference/navkit/widget.md#widget) прима своју геометрију и `parent` као именоване аргументе.
Компонента прима и свако својство које декларише:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Свако дете које гради означавање компоненте постоји већ после конструктора: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Додавање и постављање

`parent.add(child)` (или `parent=` у конструктору) прикључује виџет. Ако се дода виџету који је већ на екрану,
одмах се распоређује и монтира.

Обичан родитељ `Widget` распоређује своју децу у сопствену величину, осим ако је нека страна **везана**. Да бисте
дете поставили сами, вежите га:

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

Деца компоненте из означавања (`Dialog`, `Window`) задржавају оно што им је дато: компонента никада не распоређује
своју децу.

## Сопствени виџет, покренут без екрана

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

- Сваки руковалац `on_*` је `async def`; синхрони се одбија када се класа прави.
- Руковалац враћа True када је потрошио догађај.
- Реактивни атрибут уписан било где поново исцртава све што га је читало.

## Мењање својстава

Доделите вредност реактивном атрибуту и све што га чита ће пратити. Две ствари се одбијају или промичу:

- **Додела преко живог везивања баца изузетак.** Прво га развежите са `unbind()`.
- **Колекција мора да се замени, а не да се мења у месту**, да би се рачунала као промењена:
  `w.items = [*w.items, "new"]`, никада `w.items.append("new")`.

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

`unbind()` именује атрибут по његовој декларацији (`Widget.width`, `Label.text`), а не стрингом.

**Попустљиво** (yielding) везивање је подразумевана вредност коју обична додела замењује уместо да буде одбијена.
Преведени натписи означавања везани су на тај начин, па зато `dialog.ok.text = "~S~ave"` ради преко `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Изглед виџета задаје се са `inline_style` или `merge_style()`; његов `style` је израчунат и не може му се доделити
вредност.

## Ефекти припадају у `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) извршава функцију одмах и поново кад год се промени оно што је
прочитала. Уклањање виџета уништава његове ефекте, па виџет који може да се уклони и врати (сваки дијалог, сваки
прозор) декларише их у [`mounted()`](../../reference/navkit/widget.md#widgetmounted), која се извршава при сваком
прикључивању. Све што је изван реактивног графа (тајмер, процес) ослободите у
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

Изван покренуте петље позовите `settle()` из `navigator.testing` између промене и читања онога што је ефекат урадио.

## Налажење виџета

Нема језика упита; стабло су обични атрибути.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Да бисте дошли до | Користите |
|---|---|
| детета из означавања | његов `id` као атрибут: `dialog.ok`, `field.entry` |
| стабла | `widget.children`, `widget.parent` |
| апликације | `widget.application` (None док није прикључен) |
| онога што има тастатуру | `app.focused` |
| дијалога или менија на врху | `app.modal` |
| прозора | `desktop.windows()`, `desktop.active_window` |
| контрола дијалога | `dialog.controls()` |

`Widget.name` је оно са чиме се поклапа селектор `#name` у табели стилова; то није id.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) даје виџету тастатуру и одговара да ли је то успело: виџет
мора да има `can_focus`, да буде видљив, да није онемогућен, да је прикључен и, ако постоји дијалог на врху, да је
унутар њега. `app.focus_next()` и `app.focus_next(reverse=True)` су Tab и Shift+Tab.

**Фокус померајте у истом позиву који мења оно што се приказује**, никада из ефекта, који се извршава тек после
целе групе догађаја:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Дијалог или прозор помоћу `first_focus`, у означавању или као именовани аргумент, каже која контрола прва добија
тастатуру.

## Уклањање

`parent.remove(child)` демонтира дете и све испод њега, извршава њихове `unmounting()`, уништава њихове ефекте и
одузима фокус ако је био унутра. Виџет се касније може поново додати.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Затварање прозора и дијалога

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Никада не уклањајте дијалог или прозор из његовог родитеља ручно: `close()` такође одговара ономе ко га чека и
активира следећи прозор.

## Покретање дијалога из руковалаца

Руковалац који чека дијалог замрзава програм: он држи петљу која би исцртала дијалог и испоручила му тастере.
Покрените посао са `spawn` и вратите се:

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

`spawn` захтева покренуту апликацију; на виџету који није прикључен на њу баца изузетак.
