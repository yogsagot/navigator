<!-- source: 5d5c54aadec6 -->
# Widgeti iz Pythona

Sve što radi označavanje može se učiniti i u Pythonu: označavanje samo generira Python. Ova stranica u kodu gradi,
mijenja, veže, pronalazi, fokusira i uklanja widgete te zaokružuje pravila o koja se najčešće spotiče.

## Konstrukcija

Svaki [`Widget`](../../reference/navkit/widget.md#widget) prima svoju geometriju i `parent` kao ključne argumente.
Komponenta prima i svako svojstvo koje deklarira:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Svako dijete koje gradi označavanje komponente postoji već nakon konstruktora: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Dodavanje i smještanje

`parent.add(child)` (ili `parent=` u konstruktoru) pridružuje widget. Ako se doda widgetu koji je već na zaslonu,
odmah se raspoređuje i montira.

Običan roditelj `Widget` raspoređuje svoju djecu unutar vlastite veličine, osim ako je neka strana **vezana**. Da biste
dijete smjestili sami, vežite ga:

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

Djeca komponente iz označavanja (`Dialog`, `Window`) zadržavaju ono što dobiju: komponenta nikad ne raspoređuje svoju
djecu.

## Vlastiti widget, pokrenut bez zaslona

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

- Svaki rukovatelj `on_*` je `async def`; sinkroni se odbija već pri stvaranju klase.
- Rukovatelj vraća True kad je potrošio događaj.
- Reaktivni atribut zapisan bilo gdje ponovno iscrtava sve što ga je pročitalo.

## Mijenjanje svojstava

Dodijelite vrijednost reaktivnom atributu i sve što ga čita slijedi promjenu. Dvije se stvari odbijaju ili promaknu:

- **Dodjela preko živog vezanja baca iznimku.** Najprije ga razvežite s `unbind()`.
- **Kolekcija se mora zamijeniti, a ne mijenjati na mjestu**, da bi se računala kao promijenjena:
  `w.items = [*w.items, "new"]`, nikad `w.items.append("new")`.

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

`unbind()` imenuje atribut po njegovoj deklaraciji (`Widget.width`, `Label.text`), a ne nizom znakova.

**Popustljivo** (yielding) vezanje je zadana vrijednost koju obična dodjela zamjenjuje umjesto da je odbije. Prevedeni
natpisi iz označavanja vezani su na taj način, zato `dialog.ok.text = "~S~ave"` radi preko `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Izgled widgeta zadaje se s `inline_style` ili `merge_style()`; njegov `style` je izračunat i ne može mu se dodijeliti
vrijednost.

## Efekti pripadaju u `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) izvršava funkciju odmah i ponovno kad god se promijeni ono što je
pročitala. Uklanjanje widgeta poništava njegove efekte, pa widget koji se može ukloniti i vratiti (svaki dijaloški
okvir, svaki prozor) deklarira ih u [`mounted()`](../../reference/navkit/widget.md#widgetmounted), koja se izvršava pri
svakom pridruživanju. Sve izvan reaktivnog grafa (mjerač vremena, proces) oslobodite u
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

Izvan pokrenute petlje pozovite `settle()` iz `navigator.testing` između promjene i čitanja onoga što je efekt učinio.

## Pronalaženje widgeta

Nema jezika upita; stablo su obični atributi.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Što doseći | Čime |
|---|---|
| dijete iz označavanja | njegov `id` kao atribut: `dialog.ok`, `field.entry` |
| stablo | `widget.children`, `widget.parent` |
| aplikaciju | `widget.application` (None dok nije pridružen) |
| ono što ima tipkovnicu | `app.focused` |
| dijaloški okvir ili izbornik na vrhu | `app.modal` |
| prozore | `desktop.windows()`, `desktop.active_window` |
| kontrole dijaloškog okvira | `dialog.controls()` |

`Widget.name` je ono što odgovara selektoru `#name` u stilskoj tablici; to nije id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) daje widgetu tipkovnicu i odgovara je li to uspjelo: widget
mora imati `can_focus`, biti vidljiv, ne smije biti onemogućen, mora biti pridružen i nalaziti se unutar dijaloškog
okvira na vrhu, ako postoji. `app.focus_next()` i `app.focus_next(reverse=True)` su Tab i Shift+Tab.

**Premjestite fokus u istom pozivu koji mijenja ono što se prikazuje**, nikad iz efekta, koji se izvršava tek nakon
cijele skupine događaja:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dijaloški okvir ili prozor kaže koja kontrola prva dobiva tipkovnicu pomoću `first_focus`, u označavanju ili kao
ključni argument.

## Uklanjanje

`parent.remove(child)` demontira dijete i sve ispod njega, izvršava njihov `unmounting()`, poništava njihove efekte i
odbacuje fokus ako je bio unutra. Widget se kasnije može ponovno dodati.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Zatvaranje prozora i dijaloških okvira

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nikad ne uklanjajte dijaloški okvir ili prozor iz njegova roditelja ručno: `close()` također odgovara onome tko ga
čeka i aktivira sljedeći prozor.

## Pokretanje dijaloških okvira iz rukovatelja

Rukovatelj koji čeka dijaloški okvir zamrzava program: drži petlju koja bi iscrtala dijaloški okvir i isporučila mu
tipke. Pokrenite posao sa `spawn` i vratite se:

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

`spawn` treba pokrenutu aplikaciju; baca iznimku na widgetu koji joj nije pridružen.
