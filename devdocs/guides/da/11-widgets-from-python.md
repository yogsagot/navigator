<!-- source: 5d5c54aadec6 -->
# Widgets fra Python

Alt, hvad markup gør, kan gøres i Python: markup genererer bare Python. Denne side bygger, ændrer, binder, finder,
giver fokus til og fjerner widgets i kode og slutter med de regler, der bider.

## Oprettelse

Hver [`Widget`](../../reference/navkit/widget.md#widget) tager sin geometri og `parent` som nøgleordsargumenter. En
komponent tager også hver egenskab, den erklærer:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Hvert barn, som en komponents markup bygger, er der allerede efter konstruktøren: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Tilføjelse og placering

`parent.add(child)` (eller `parent=` i konstruktøren) tilknytter en widget. Tilføjes den til en widget, der allerede
er på skærmen, bliver den lagt ud og monteret med det samme.

En almindelig `Widget` som forælder lægger sine børn ud i sin egen størrelse, medmindre en side er **bundet**. For selv
at placere et barn binder du det:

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

Børn af en markup-komponent (en `Dialog`, et `Window`) beholder det, de får: en komponent lægger aldrig sine børn ud.

## En widget af din egen, kørt headless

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

- Hver `on_*`-handler er `async def`; en synkron afvises, når klassen oprettes.
- En handler returnerer True, når den har forbrugt hændelsen.
- En reaktiv attribut, der skrives hvor som helst, gentegner det, der har læst den.

## Ændring af egenskaber

Tildel en reaktiv attribut, og alt, hvad der læser den, følger med. To ting bliver afvist eller overset:

- **En tildeling oven på en aktiv binding rejser en undtagelse.** Fjern bindingen med `unbind()` først.
- **En samling skal erstattes, ikke ændres**, for at tælle som ændret: `w.items = [*w.items, "new"]`, aldrig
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

`unbind()` angiver attributten ved dens erklæring (`Widget.width`, `Label.text`), ikke ved en streng.

En **vigende** (yielding) binding er en standardværdi, som en almindelig tildeling erstatter i stedet for at afvise.
Markups oversatte tekster er bundet sådan, og derfor virker `dialog.ok.text = "~S~ave"` oven på `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

En widgets udseende angives med `inline_style` eller `merge_style()`; dens `style` er beregnet og kan ikke tildeles.

## Effekter hører hjemme i `mounted()`

En [`effect`](../../reference/navkit/reactive.md#effect) kører en funktion nu og igen, hver gang det, den læste,
ændres. Når en widget fjernes, bortskaffes dens effekter, så en widget, der kan fjernes og sættes tilbage (hver
dialogboks, hvert vindue), erklærer dem i [`mounted()`](../../reference/navkit/widget.md#widgetmounted), som kører ved
hver tilknytning. Frigør alt uden for den reaktive graf (en timer, en proces) i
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

Uden for en kørende løkke kalder du `settle()` fra `navigator.testing` mellem en ændring og aflæsningen af, hvad en
effekt gjorde.

## At finde widgets

Der er intet forespørgselssprog; træet er almindelige attributter.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| For at nå | Brug |
|---|---|
| et markup-barn | dets `id` som attribut: `dialog.ok`, `field.entry` |
| træet | `widget.children`, `widget.parent` |
| programmet | `widget.application` (None, indtil den er tilknyttet) |
| det, der har tastaturet | `app.focused` |
| dialogboksen eller menuen øverst | `app.modal` |
| vinduerne | `desktop.windows()`, `desktop.active_window` |
| en dialogboks' kontrolelementer | `dialog.controls()` |

`Widget.name` er det, en `#name`-selektor i et stylesheet matcher; det er ikke et id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) giver en widget tastaturet og svarer, om det lykkedes: den
skal have `can_focus`, være synlig, ikke deaktiveret, tilknyttet og inde i den øverste dialogboks, hvis der er en.
`app.focus_next()` og `app.focus_next(reverse=True)` er Tab og Shift+Tab.

**Flyt fokus i det samme kald, som ændrer det, der vises**, aldrig fra en effekt, der først kører efter hele batchen
af hændelser:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

En dialogboks eller et vindue angiver med `first_focus`, hvilket kontrolelement der først får tastaturet, i markup
eller som nøgleordsargument.

## Fjernelse

`parent.remove(child)` afmonterer barnet og alt under det, kører deres `unmounting()`, bortskaffer deres effekter og
fjerner fokus, hvis det var derinde. Widgetten kan tilføjes igen senere.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Lukning af vinduer og dialogbokse

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Fjern aldrig en dialogboks eller et vindue fra dets forælder i hånden: `close()` svarer også den, der venter på det,
og aktiverer det næste vindue.

## At starte dialogbokse fra handlers

En handler, der venter på en dialogboks med await, får programmet til at fryse: den holder den løkke, der skulle tegne
dialogboksen og levere dens taster. Start arbejdet med `spawn` og returnér:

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

`spawn` kræver et kørende program; den rejser en undtagelse på en widget, der ikke er tilknyttet et.
