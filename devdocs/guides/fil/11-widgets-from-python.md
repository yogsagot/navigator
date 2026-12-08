<!-- source: 5d5c54aadec6 -->
# Mga widget mula sa Python

Lahat ng ginagawa ng markup ay maaaring gawin sa Python: Python lamang ang ginagawa ng markup. Gumagawa, nagbabago,
nagbi-bind, naghahanap, nagbibigay ng focus at nag-aalis ng mga widget sa code ang pahinang ito, at tinatapos ang mga
tuntuning madalas makasakit.

## Paggawa

Tumatanggap ang bawat [`Widget`](../../reference/navkit/widget.md#widget) ng geometry at `parent` nito bilang mga
keyword. Tumatanggap din ang component ng bawat property na idinedeklara nito:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Naroon na pagkatapos ng constructor ang bawat anak na binubuo ng markup ng component: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Pagdaragdag at paglalagay

Ikinakabit ng `parent.add(child)` (o ng `parent=` sa constructor) ang isang widget. Kapag idinagdag sa widget na nasa
screen na, inaayos ang layout nito at mina-mount ito agad.

Inilalatag ng karaniwang `Widget` na parent ang mga anak nito sa sarili nitong laki maliban kung **naka-bind** ang isang
gilid. Para ikaw mismo ang maglagay ng anak, i-bind ito:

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

Pinananatili ng mga anak ng markup component (isang `Dialog`, isang `Window`) ang ibinigay sa kanila: hindi kailanman
inilalatag ng component ang mga anak nito.

## Sariling widget, pinatakbo nang headless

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

- Bawat handler na `on_*` ay `async def`; tinatanggihan ang synchronous na handler kapag ginagawa ang class.
- Nagbabalik ng True ang handler kapag ginamit nito ang event.
- Ang reactive attribute na isinulat saanman ay nagre-repaint ng anumang bumasa rito.

## Pagbabago ng mga property

Mag-assign sa isang reactive attribute at susunod ang lahat ng bumabasa rito. Dalawang bagay ang tinatanggihan o
nalalampasan:

- **Nagre-raise ng exception ang pag-assign sa ibabaw ng live na binding.** I-`unbind()` muna ito.
- **Dapat palitan ang collection, hindi baguhin sa loob**, para ituring itong nagbago: `w.items = [*w.items, "new"]`,
  hindi kailanman `w.items.append("new")`.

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

Pinangangalanan ng `unbind()` ang attribute ayon sa deklarasyon nito (`Widget.width`, `Label.text`), hindi sa string.

Ang **yielding** na binding ay isang default na pinapalitan ng simpleng assignment sa halip na tanggihan. Ganoon naka-bind
ang mga isinaling caption ng markup, kaya gumagana ang `dialog.ok.text = "~S~ave"` sa ibabaw ng `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Ang hitsura ng widget ay isinusulat gamit ang `inline_style` o `merge_style()`; computed ang `style` nito at hindi
maaaring i-assign.

## Ang mga effect ay nasa `mounted()`

Pinapatakbo ng [`effect`](../../reference/navkit/reactive.md#effect) ang isang function ngayon at muli tuwing nagbabago
ang binasa nito. Dini-dispose ng pag-alis ng widget ang mga effect nito, kaya ang widget na maaaring alisin at ibalik
(bawat dialog, bawat window) ay nagdedeklara sa kanila sa
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), na tumatakbo sa bawat pagkakabit. Pakawalan ang anumang
nasa labas ng reactive graph (timer, process) sa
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

Sa labas ng tumatakbong loop, tawagin ang `settle()` mula sa `navigator.testing` sa pagitan ng pagbabago at ng
pagbasa sa ginawa ng isang effect.

## Paghahanap ng mga widget

Walang query language; ang tree ay mga simpleng attribute.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Para maabot | Gamitin |
|---|---|
| anak sa markup | ang `id` nito bilang attribute: `dialog.ok`, `field.entry` |
| ang tree | `widget.children`, `widget.parent` |
| ang application | `widget.application` (None hangga't hindi nakakabit) |
| ang may hawak ng keyboard | `app.focused` |
| ang dialog o menu na nasa ibabaw | `app.modal` |
| ang mga window | `desktop.windows()`, `desktop.active_window` |
| ang mga control ng dialog | `dialog.controls()` |

Ang `Widget.name` ang tinutugma ng selector na `#name` sa isang stylesheet; hindi ito id.

## Focus

Ibinibigay ng [`focus()`](../../reference/navkit/widget.md#widgetfocus) ang keyboard sa isang widget at sinasagot kung
nagawa nito: dapat ay may `can_focus` ito, nakikita, hindi naka-disable, nakakabit, at nasa loob ng dialog na nasa
ibabaw kung mayroon. Ang `app.focus_next()` at `app.focus_next(reverse=True)` ay ang Tab at Shift+Tab.

**Ilipat ang focus sa parehong tawag na nagbabago sa ipinapakita**, hindi kailanman mula sa isang effect, na tumatakbo
lamang pagkatapos ng buong batch ng mga event:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Sinasabi ng dialog o window kung aling control ang unang makakakuha ng keyboard gamit ang `first_focus`, sa markup o
bilang keyword.

## Pag-aalis

Ina-unmount ng `parent.remove(child)` ang anak at lahat ng nasa ilalim nito, pinapatakbo ang kanilang `unmounting()`,
dini-dispose ang kanilang mga effect at inaalis ang focus kung nasa loob ito. Maaaring idagdag muli ang widget mamaya.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Pagsasara ng mga window at dialog

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Huwag kailanman mano-manong alisin ang dialog o window mula sa parent nito: sinasagot din ng `close()` ang sinumang
nag-a-await dito at ina-activate ang susunod na window.

## Pagsisimula ng mga dialog mula sa mga handler

Pinapahinto ang program ng handler na nag-a-await ng dialog: hawak nito ang loop na magpi-paint sana ng dialog at
maghahatid ng mga key nito. Simulan ang gawain gamit ang `spawn` at bumalik:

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

Kailangan ng `spawn` ang tumatakbong application; nagre-raise ito ng exception sa widget na hindi nakakabit sa isa.
