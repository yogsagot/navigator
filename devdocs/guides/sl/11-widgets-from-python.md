<!-- source: 5d5c54aadec6 -->
# Gradniki iz Pythona

Vse, kar zmorejo oznake, se da narediti v Pythonu: oznake le generirajo Python. Ta stran v kodi ustvarja, spreminja,
veže, išče, fokusira in odstranjuje gradnike ter povzame pravila, ob katera se najpogosteje spotaknemo.

## Ustvarjanje

Vsak [`Widget`](../../reference/navkit/widget.md#widget) sprejme svojo geometrijo in `parent` kot imenovana argumenta.
Komponenta sprejme tudi vsako lastnost, ki jo deklarira:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Vsak otrok, ki ga sestavijo oznake komponente, je po konstruktorju že na mestu: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Dodajanje in postavitev

`parent.add(child)` (ali `parent=` v konstruktorju) pripne gradnik. Če ga dodate gradniku, ki je že na zaslonu, se
takoj razporedi in vpne.

Navaden starš `Widget` razporedi svoje otroke na lastno velikost, razen če je kakšna stranica **vezana**. Če želite
otroka postaviti sami, ga vežite:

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

Otroci komponente iz oznak (`Dialog`, `Window`) obdržijo, kar dobijo: komponenta svojih otrok nikoli ne razporeja.

## Lasten gradnik, zagnan brez zaslona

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

- Vsak obravnavalnik `on_*` je `async def`; sinhronega zavrne že ob nastanku razreda.
- Obravnavalnik vrne True, ko je dogodek porabil.
- Reaktivni atribut, zapisan kjer koli, ponovno izriše vse, kar ga je prebralo.

## Spreminjanje lastnosti

Priredite reaktivni atribut in vse, kar ga bere, mu sledi. Dve stvari se zavrneta ali spregledata:

- **Prirejanje čez živo vezavo sproži izjemo.** Najprej jo razvežite z `unbind()`.
- **Zbirko je treba zamenjati, ne spremeniti**, da šteje kot spremenjena: `w.items = [*w.items, "new"]`, nikoli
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

`unbind()` poimenuje atribut po njegovi deklaraciji (`Widget.width`, `Label.text`), ne z nizom.

**Popustljiva** (yielding) vezava je privzeta vrednost, ki jo navadno prirejanje zamenja, namesto da bi ga zavrnila.
Prevedeni napisi iz oznak so vezani tako, zato `dialog.ok.text = "~S~ave"` deluje čez `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Videz gradnika se določa z `inline_style` ali `merge_style()`; njegov `style` je izračunan in ga ni mogoče prirediti.

## Učinki sodijo v `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) izvede funkcijo takoj in nato vsakič, ko se spremeni, kar je
prebrala. Odstranitev gradnika zavrže njegove učinke, zato jih gradnik, ki ga je mogoče odstraniti in vrniti (vsako
pogovorno okno, vsako okno), deklarira v [`mounted()`](../../reference/navkit/widget.md#widgetmounted), ki se izvede
ob vsakem pripenjanju. Kar je zunaj reaktivnega grafa (časovnik, proces), sprostite v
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

Zunaj delujoče zanke med spremembo in branjem tega, kar je naredil učinek, pokličite `settle()` iz
`navigator.testing`.

## Iskanje gradnikov

Poizvedovalnega jezika ni; drevo so navadni atributi.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Do česa | Uporabite |
|---|---|
| otrok iz oznak | njegov `id` kot atribut: `dialog.ok`, `field.entry` |
| drevo | `widget.children`, `widget.parent` |
| aplikacija | `widget.application` (None, dokler gradnik ni pripet) |
| kar ima tipkovnico | `app.focused` |
| pogovorno okno ali meni na vrhu | `app.modal` |
| okna | `desktop.windows()`, `desktop.active_window` |
| kontrolniki pogovornega okna | `dialog.controls()` |

`Widget.name` je tisto, čemur ustreza izbirnik `#name` v slogovni datoteki; to ni id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) da gradniku tipkovnico in odgovori, ali je to uspelo:
gradnik mora imeti `can_focus`, biti viden, ne onemogočen, pripet in znotraj pogovornega okna na vrhu, če je kakšno.
`app.focus_next()` in `app.focus_next(reverse=True)` sta Tab in Shift+Tab.

**Fokus premaknite v istem klicu, ki spremeni, kar je prikazano**, nikoli iz učinka, ki se izvede šele po celem
paketu dogodkov:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Pogovorno okno ali okno pove, kateri kontrolnik dobi tipkovnico prvi, s `first_focus`, v oznakah ali kot imenovani
argument.

## Odstranjevanje

`parent.remove(child)` izpne otroka in vse pod njim, izvede njihove `unmounting()`, zavrže njihove učinke in odvzame
fokus, če je bil znotraj. Gradnik je mogoče pozneje znova dodati.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Zapiranje oken in pogovornih oken

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Pogovornega okna ali okna nikoli ne odstranjujte iz starša ročno: `close()` tudi odgovori tistemu, ki ga čaka, in
aktivira naslednje okno.

## Zagon pogovornih oken iz obravnavalnikov

Obravnavalnik, ki z `await` čaka na pogovorno okno, zamrzne program: drži zanko, ki bi pogovorno okno izrisala in mu
dostavila tipke. Delo zaženite s `spawn` in se vrnite:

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

`spawn` potrebuje delujočo aplikacijo; na gradniku, ki ni pripet nanjo, sproži izjemo.
