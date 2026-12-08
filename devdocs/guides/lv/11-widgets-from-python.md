<!-- source: 5d5c54aadec6 -->
# Logrīki no Python

Visu, ko dara iezīmēšana, var izdarīt Python: iezīmēšana tikai ģenerē Python kodu. Šajā lapā logrīki tiek veidoti,
mainīti, piesaistīti, atrasti, fokusēti un noņemti kodā, un aplūkoti noteikumi, kas iekož.

## Veidošana

Katrs [`Widget`](../../reference/navkit/widget.md#widget) pieņem savu ģeometriju un `parent` kā atslēgvārdu
argumentus. Komponents pieņem arī katru īpašību, ko tas deklarē:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Katrs bērns, ko būvē komponenta iezīmēšana, pēc konstruktora jau ir klāt: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Pievienošana un izvietojums

`parent.add(child)` (vai `parent=` konstruktorā) piestiprina logrīku. Ja to pievieno logrīkam, kas jau ir uz ekrāna,
tas uzreiz tiek izkārtots un uzmontēts.

Parasts `Widget` vecāks izkārto savus bērnus pa savu izmēru, ja vien kāda mala nav **piesaistīta**. Lai bērnu
novietotu pats, piesaistiet to:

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

Iezīmēšanas komponenta (`Dialog`, `Window`) bērni patur to, kas tiem dots: komponents savus bērnus nekad neizkārto.

## Savs logrīks, palaists bez ekrāna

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

- Katrs `on_*` apstrādātājs ir `async def`; sinhrons tiek noraidīts jau klases izveides brīdī.
- Apstrādātājs atgriež True, ja tas notikumu ir patērējis.
- Reaktīvs atribūts, kur vien tas ierakstīts, pārzīmē visu, kas to lasīja.

## Īpašību mainīšana

Piešķiriet reaktīvam atribūtam vērtību, un viss, kas to lasa, seko. Divas lietas tiek noraidītas vai palaistas
garām:

- **Piešķiršana pāri dzīvai piesaistei izraisa izņēmumu.** Vispirms to atsaistiet ar `unbind()`.
- **Kolekcija ir jāaizstāj, nevis jāmaina**, lai tā skaitītos mainīta: `w.items = [*w.items, "new"]`, nekad
  `w.items.append("new")`.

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

`unbind()` nosauc atribūtu pēc tā deklarācijas (`Widget.width`, `Label.text`), nevis ar virkni.

**Piekāpīga** (yielding) piesaiste ir noklusējums, ko parasta piešķiršana aizstāj, nevis noraida. Iezīmēšanas
tulkotie paraksti ir piesaistīti tieši tā, tāpēc `dialog.ok.text = "~S~ave"` darbojas pāri `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Logrīka izskatu nosaka ar `inline_style` vai `merge_style()`; tā `style` ir aprēķināta vērtība, un to nevar piešķirt.

## Efekti pieder `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) izpilda funkciju tagad un atkal ikreiz, kad mainās tas, ko tā
nolasīja. Logrīka noņemšana likvidē tā efektus, tāpēc logrīks, ko var noņemt un ielikt atpakaļ (katrs dialogs, katrs
logs), tos deklarē [`mounted()`](../../reference/navkit/widget.md#widgetmounted), kas izpildās pie katras
piestiprināšanas. Visu, kas ir ārpus reaktīvā grafa (taimeri, procesu), atbrīvojiet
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

Ārpus strādājoša cikla starp izmaiņu un efekta paveiktā nolasīšanu izsauciet `settle()` no `navigator.testing`.

## Logrīku atrašana

Vaicājumu valodas nav; koks sastāv no parastiem atribūtiem.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Lai sasniegtu | Lietojiet |
|---|---|
| iezīmēšanas bērnu | tā `id` kā atribūtu: `dialog.ok`, `field.entry` |
| koku | `widget.children`, `widget.parent` |
| lietotni | `widget.application` (None, līdz logrīks piestiprināts) |
| to, kam ir tastatūra | `app.focused` |
| dialogu vai izvēlni augšpusē | `app.modal` |
| logus | `desktop.windows()`, `desktop.active_window` |
| dialoga vadīklas | `dialog.controls()` |

`Widget.name` ir tas, kam atbilst selektors `#name` stila lapā; tas nav id.

## Fokuss

[`focus()`](../../reference/navkit/widget.md#widgetfocus) nodod logrīkam tastatūru un atbild, vai tas izdevās:
logrīkam jābūt ar `can_focus`, redzamam, ne atspējotam, piestiprinātam un augšējā dialoga iekšienē, ja tāds ir.
`app.focus_next()` un `app.focus_next(reverse=True)` ir Tab un Shift+Tab.

**Pārvietojiet fokusu tajā pašā izsaukumā, kas maina redzamo**, nekad no efekta, kas izpildās tikai pēc visas
notikumu paketes:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialogs vai logs norāda, kura vadīkla saņem tastatūru pirmā, ar `first_focus` — iezīmēšanā vai kā atslēgvārda
argumentu.

## Noņemšana

`parent.remove(child)` nomontē bērnu un visu zem tā, izpilda to `unmounting()`, likvidē to efektus un atbrīvo
fokusu, ja tas bija iekšā. Logrīku vēlāk var pievienot atkal.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Logu un dialogu aizvēršana

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nekad nenoņemiet dialogu vai logu no tā vecāka ar roku: `close()` arī atbild tam, kas to gaida, un aktivizē nākamo
logu.

## Dialogu palaišana no apstrādātājiem

Apstrādātājs, kas gaida dialogu, iesaldē programmu: tas aizņem ciklu, kuram būtu jāzīmē dialogs un jāpiegādā
tā taustiņi. Palaidiet darbu ar `spawn` un atgriezieties:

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

`spawn` vajag strādājošu lietotni; logrīkam, kas tai nav piestiprināts, tas izraisa izņēmumu.
