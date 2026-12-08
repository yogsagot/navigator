<!-- source: 5d5c54aadec6 -->
# Widgeter fra Python

Alt markering gjør, kan gjøres i Python: markering genererer bare Python. Denne siden bygger, endrer, binder, finner,
gir fokus til og fjerner widgeter i kode, og avslutter med reglene som biter.

## Å konstruere

Hver [`Widget`](../../reference/navkit/widget.md#widget) tar geometrien sin og `parent` som nøkkelordargumenter. En
komponent tar også hver egenskap den deklarerer:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Hvert barn markeringen til en komponent bygger, finnes allerede etter konstruktøren: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Å legge til og plassere

`parent.add(child)` (eller `parent=` i konstruktøren) kobler til en widget. Legges den til en widget som allerede er på
skjermen, blir den lagt ut og montert med en gang.

En vanlig `Widget` som forelder legger ut barna sine i sin egen størrelse med mindre en side er **bundet**. For å
plassere et barn selv, bind det:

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

Barn av en markeringskomponent (en `Dialog`, et `Window`) beholder det de får: en komponent legger aldri ut barna sine.

## En egen widget, kjørt uten skjerm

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

- Hver `on_*`-behandler er `async def`; en synkron en blir avvist når klassen lages.
- En behandler returnerer True når den har konsumert hendelsen.
- Et reaktivt attributt som skrives hvor som helst, tegner på nytt alt som leste det.

## Å endre egenskaper

Tilordne et reaktivt attributt, og alt som leser det, følger etter. To ting blir avvist eller oversett:

- **Å tilordne over en levende binding kaster et unntak.** Løs den opp med `unbind()` først.
- **En samling må erstattes, ikke endres på stedet**, for å telle som endret: `w.items = [*w.items, "new"]`, aldri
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

`unbind()` navngir attributtet ved deklarasjonen (`Widget.width`, `Label.text`), ikke ved en streng.

En **vikende** binding (yielding) er en standardverdi som en vanlig tilordning erstatter i stedet for å avvise.
Markeringens oversatte tekster er bundet slik, og det er derfor `dialog.ok.text = "~S~ave"` virker over `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Utseendet til en widget skrives med `inline_style` eller `merge_style()`; dens `style` er beregnet og kan ikke
tilordnes.

## Effekter hører hjemme i `mounted()`

En [`effect`](../../reference/navkit/reactive.md#effect) kjører en funksjon nå og igjen hver gang det den leste,
endres. Når en widget fjernes, ryddes effektene dens bort, så en widget som kan fjernes og settes tilbake (hver
dialogboks, hvert vindu) deklarerer dem i [`mounted()`](../../reference/navkit/widget.md#widgetmounted), som kjører
ved hver tilkobling. Frigjør alt utenfor den reaktive grafen (en tidtaker, en prosess) i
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

Utenfor en kjørende løkke kaller du `settle()` fra `navigator.testing` mellom en endring og lesingen av hva en effekt
gjorde.

## Å finne widgeter

Det finnes ikke noe spørrespråk; treet er vanlige attributter.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| For å nå | Bruk |
|---|---|
| et barn fra markering | dets `id` som attributt: `dialog.ok`, `field.entry` |
| treet | `widget.children`, `widget.parent` |
| applikasjonen | `widget.application` (None til den er tilkoblet) |
| det som har tastaturet | `app.focused` |
| dialogboksen eller menyen øverst | `app.modal` |
| vinduene | `desktop.windows()`, `desktop.active_window` |
| kontrollene i en dialogboks | `dialog.controls()` |

`Widget.name` er det en `#name`-selektor i et stilark treffer; det er ikke en id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) gir en widget tastaturet og svarer om det gikk: den må ha
`can_focus`, være synlig, ikke deaktivert, tilkoblet, og ligge inne i dialogboksen øverst hvis det finnes en.
`app.focus_next()` og `app.focus_next(reverse=True)` er Tab og Shift+Tab.

**Flytt fokuset i det samme kallet som endrer det som vises**, aldri fra en effekt, som kjører først etter hele bunten
med hendelser:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

En dialogboks eller et vindu sier hvilken kontroll som får tastaturet først med `first_focus`, i markering eller som
nøkkelordargument.

## Å fjerne

`parent.remove(child)` avmonterer barnet og alt under det, kjører deres `unmounting()`, rydder bort effektene deres og
fjerner fokuset hvis det var der inne. Widgeten kan legges til igjen senere.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Å lukke vinduer og dialogbokser

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Fjern aldri en dialogboks eller et vindu fra forelderen for hånd: `close()` svarer også den som venter på den, og
aktiverer neste vindu.

## Å starte dialogbokser fra behandlere

En behandler som venter på en dialogboks med await, fryser programmet: den holder løkken som skulle tegnet dialogboksen
og levert tastene til den. Start arbeidet med `spawn` og returner:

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

`spawn` trenger et kjørende program; det kaster et unntak på en widget som ikke er koblet til et.
