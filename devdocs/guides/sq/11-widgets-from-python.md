<!-- source: 5d5c54aadec6 -->
# Widget-et nga Python

Gjithçka që bën shënjimi mund të bëhet në Python: shënjimi vetëm gjeneron Python. Kjo faqe ndërton, ndryshon, lidh,
gjen, fokuson dhe heq widget-e në kod, dhe mbyllet me rregullat që të kafshojnë.

## Ndërtimi

Çdo [`Widget`](../../reference/navkit/widget.md#widget) e merr gjeometrinë dhe `parent` si argumente me emër. Një
komponent merr gjithashtu çdo veti që deklaron:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Çdo fëmijë që ndërton shënjimi i një komponenti ekziston tashmë pas konstruktorit: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Shtimi dhe vendosja

`parent.add(child)` (ose `parent=` në konstruktor) bashkëngjit një widget. Kur shtohet në një widget që është tashmë në
ekran, ai vendoset në paraqitje dhe montohet menjëherë.

Një prind i thjeshtë `Widget` i shtrin fëmijët e tij në madhësinë e vet, përveç rasteve kur një anë është **e lidhur**.
Për ta vendosur vetë një fëmijë, lidheni:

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

Fëmijët e një komponenti me shënjim (një `Dialog`, një `Window`) ruajnë atë që u jepet: një komponent nuk i shtrin
kurrë vetë fëmijët e tij.

## Një widget i juaji, i ekzekutuar pa ekran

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

- Çdo trajtues `on_*` është `async def`; një trajtues sinkron refuzohet kur krijohet klasa.
- Një trajtues kthen True kur e ka konsumuar ngjarjen.
- Një atribut reaktiv i shkruar kudo rivizaton gjithçka që e ka lexuar.

## Ndryshimi i vetive

Caktoni një atribut reaktiv dhe gjithçka që e lexon e ndjek. Dy gjëra refuzohen ose humbasin:

- **Caktimi mbi një lidhje të gjallë ngre një përjashtim.** Më parë zgjidhni lidhjen me `unbind()`.
- **Një koleksion duhet zëvendësuar, jo ndryshuar në vend**, që të llogaritet si i ndryshuar:
  `w.items = [*w.items, "new"]`, kurrë `w.items.append("new")`.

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

`unbind()` e emërton atributin me deklaratën e tij (`Widget.width`, `Label.text`), jo me një varg.

Një lidhje **që lëshon vendin** (yielding) është një parazgjedhje që një caktim i thjeshtë e zëvendëson në vend që të
refuzohet. Titujt e përkthyer të shënjimit lidhen në këtë mënyrë, prandaj `dialog.ok.text = "~S~ave"` funksionon mbi
`text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Pamja e një widget-i përcaktohet me `inline_style` ose `merge_style()`; `style` i tij është i llogaritur dhe nuk mund
të caktohet.

## Efektet i përkasin `mounted()`

Një [`effect`](../../reference/navkit/reactive.md#effect) ekzekuton një funksion tani dhe sërish sa herë që ndryshon
ajo që lexoi. Heqja e një widget-i i asgjëson efektet e tij, prandaj një widget që mund të hiqet dhe të vendoset sërish
(çdo kuti dialogu, çdo dritare) i deklaron ato në [`mounted()`](../../reference/navkit/widget.md#widgetmounted), e cila
ekzekutohet në çdo bashkëngjitje. Lironi çdo gjë jashtë grafit reaktiv (një kohëmatës, një proces) në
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

Jashtë një cikli në ekzekutim, thirrni `settle()` nga `navigator.testing` mes një ndryshimi dhe leximit të asaj që bëri
një efekt.

## Gjetja e widget-eve

Nuk ka gjuhë pyetësore; pema është atribute të thjeshta.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Për të arritur | Përdorni |
|---|---|
| një fëmijë të shënjimit | `id`-në e tij si atribut: `dialog.ok`, `field.entry` |
| pemën | `widget.children`, `widget.parent` |
| aplikacionin | `widget.application` (None derisa të bashkëngjitet) |
| atë që ka tastierën | `app.focused` |
| kutinë e dialogut ose menynë sipër | `app.modal` |
| dritaret | `desktop.windows()`, `desktop.active_window` |
| kontrollet e një kutie dialogu | `dialog.controls()` |

`Widget.name` është ajo me të cilën përputhet një përzgjedhës `#name` në një fletë stili; nuk është id.

## Fokusi

[`focus()`](../../reference/navkit/widget.md#widgetfocus) i jep një widget-i tastierën dhe përgjigjet nëse mundi: ai
duhet të ketë `can_focus`, të jetë i dukshëm, jo i çaktivizuar, i bashkëngjitur dhe brenda kutisë së dialogut sipër,
nëse ka një të tillë. `app.focus_next()` dhe `app.focus_next(reverse=True)` janë Tab dhe Shift+Tab.

**Zhvendoseni fokusin në të njëjtën thirrje që ndryshon atë që shfaqet**, kurrë nga një efekt, i cili ekzekutohet vetëm
pas gjithë paketës së ngjarjeve:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Një kuti dialogu ose dritare e thotë me `first_focus`, në shënjim ose si argument me emër, cili kontroll e merr i pari
tastierën.

## Heqja

`parent.remove(child)` çmonton fëmijën dhe gjithçka nën të, ekzekuton `unmounting()` e tyre, asgjëson efektet e tyre
dhe e heq fokusin nëse ishte brenda. Widget-i mund të shtohet sërish më vonë.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Mbyllja e dritareve dhe e kutive të dialogut

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Mos e hiqni kurrë me dorë një kuti dialogu ose një dritare nga prindi i saj: `close()` i përgjigjet gjithashtu kujtdo
që e pret dhe aktivizon dritaren tjetër.

## Nisja e kutive të dialogut nga trajtuesit

Një trajtues që pret një kuti dialogu me `await` e ngrin programin: ai mban ciklin që do ta vizatonte kutinë e
dialogut dhe do t'i dorëzonte tastet. Nisni punën me `spawn` dhe kthehuni:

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

`spawn` ka nevojë për një aplikacion në ekzekutim; ngre një përjashtim për një widget që nuk është i bashkëngjitur në
një të tillë.
