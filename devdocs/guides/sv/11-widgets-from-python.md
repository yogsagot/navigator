<!-- source: 5d5c54aadec6 -->
# Widgetar från Python

Allt som märkspråket gör kan göras i Python: märkspråket genererar bara Python. Den här sidan skapar, ändrar, binder,
hittar, ger fokus åt och tar bort widgetar i kod, och avslutar med de regler som brukar ställa till det.

## Att skapa

Varje [`Widget`](../../reference/navkit/widget.md#widget) tar sin geometri och `parent` som nyckelordsargument. En
komponent tar också varje egenskap som den deklarerar:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Varje barn som en komponents märkning bygger finns redan efter konstruktorn: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Att lägga till och placera

`parent.add(child)` (eller `parent=` i konstruktorn) fäster en widget. Läggs den till en widget som redan finns på
skärmen, får den sin layout och monteras genast.

En vanlig `Widget`-förälder lägger ut sina barn i sin egen storlek om inte en sida är **bunden**. För att själv
placera ett barn, bind det:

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

Barn till en komponent i märkspråket (en `Dialog`, ett `Window`) behåller det de får: en komponent lägger aldrig ut
sina barn.

## En egen widget, körd utan skärm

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

- Varje `on_*`-hanterare är `async def`; en synkron vägras när klassen skapas.
- En hanterare returnerar True när den förbrukade händelsen.
- Ett reaktivt attribut som skrivs var som helst ritar om allt som läste det.

## Att ändra egenskaper

Tilldela ett reaktivt attribut så följer allt som läser det. Två saker vägras eller missas:

- **En tilldelning över en levande bindning kastar ett undantag.** Lös upp bindningen med `unbind()` först.
- **En samling måste ersättas, inte ändras på plats**, för att räknas som ändrad: `w.items = [*w.items, "new"]`,
  aldrig `w.items.append("new")`.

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

`unbind()` anger attributet med dess deklaration (`Widget.width`, `Label.text`), inte med en sträng.

En **eftergivande** (yielding) bindning är ett standardvärde som en vanlig tilldelning ersätter i stället för att
vägras. Märkspråkets översatta rubriker binds på det sättet, vilket är varför `dialog.ok.text = "~S~ave"` fungerar
över `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

En widgets utseende anges med `inline_style` eller `merge_style()`; dess `style` är beräknad och kan inte tilldelas.

## Effekter hör hemma i `mounted()`

En [`effect`](../../reference/navkit/reactive.md#effect) kör en funktion nu och sedan igen varje gång det den läste
ändras. När en widget tas bort kasseras dess effekter, så en widget som kan tas bort och sättas tillbaka (varje
dialogruta, varje fönster) deklarerar dem i [`mounted()`](../../reference/navkit/widget.md#widgetmounted), som körs
vid varje fästning. Släpp allt utanför den reaktiva grafen (en timer, en process) i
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

Utanför en körande loop anropar du `settle()` från `navigator.testing` mellan en ändring och läsningen av vad en
effekt gjorde.

## Att hitta widgetar

Det finns inget frågespråk; trädet är vanliga attribut.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| För att nå | Använd |
|---|---|
| ett barn från märkspråket | dess `id` som attribut: `dialog.ok`, `field.entry` |
| trädet | `widget.children`, `widget.parent` |
| programmet | `widget.application` (None tills den är fäst) |
| det som har tangentbordet | `app.focused` |
| dialogrutan eller menyn överst | `app.modal` |
| fönstren | `desktop.windows()`, `desktop.active_window` |
| en dialogrutas kontroller | `dialog.controls()` |

`Widget.name` är det som en `#name`-selektor i en formatmall matchar; det är inget id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) ger en widget tangentbordet och svarar om det gick: den måste
ha `can_focus`, vara synlig, inte inaktiverad, fäst och ligga inuti dialogrutan överst om det finns en.
`app.focus_next()` och `app.focus_next(reverse=True)` är Tab och Shift+Tab.

**Flytta fokus i samma anrop som ändrar vad som visas**, aldrig från en effekt, som körs först efter hela omgången
(batch) av händelser:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

En dialogruta eller ett fönster anger vilken kontroll som får tangentbordet först med `first_focus`, i märkspråket
eller som nyckelordsargument.

## Att ta bort

`parent.remove(child)` avmonterar barnet och allt under det, kör deras `unmounting()`, kasserar deras effekter och
släpper fokus om det låg därinne. Widgeten kan läggas till igen senare.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Att stänga fönster och dialogrutor

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ta aldrig bort en dialogruta eller ett fönster från sin förälder för hand: `close()` svarar också den som väntar på
den och aktiverar nästa fönster.

## Att starta dialogrutor från hanterare

En hanterare som väntar på en dialogruta med await fryser programmet: den håller den loop som skulle rita dialogrutan
och leverera dess tangenter. Starta arbetet med `spawn` och returnera:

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

`spawn` behöver ett körande program; den kastar ett undantag på en widget som inte är fäst vid ett.
