<!-- source: 5d5c54aadec6 -->
# Widgets vanuit Python

Alles wat opmaak doet, kan ook in Python: opmaak genereert alleen Python. Deze pagina bouwt, wijzigt, bindt, vindt,
focust en verwijdert widgets in code, en sluit af met de regels waaraan u zich kunt branden.

## Aanmaken

Elke [`Widget`](../../reference/navkit/widget.md#widget) krijgt zijn geometrie en `parent` als sleutelwoordargumenten.
Een component krijgt daarnaast elke eigenschap die hij declareert:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Elk kind dat de opmaak van een component bouwt, bestaat al na de constructor: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Toevoegen en plaatsen

`parent.add(child)` (of `parent=` in de constructor) hangt een widget aan. Toegevoegd aan een widget die al op het
scherm staat, wordt hij meteen ingedeeld en gekoppeld (mount).

Een gewone `Widget` als ouder deelt zijn kinderen in binnen zijn eigen grootte, tenzij een zijde **gebonden** is. Om
een kind zelf te plaatsen, bindt u het:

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

Kinderen van een opmaakcomponent (een `Dialog`, een `Window`) houden wat ze krijgen: een component deelt zijn kinderen
nooit in.

## Een eigen widget, headless uitgevoerd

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

- Elke `on_*`-handler is `async def`; een synchrone wordt geweigerd wanneer de klasse wordt aangemaakt.
- Een handler geeft True terug wanneer hij de event heeft verwerkt.
- Een reactief attribuut, waar ook geschreven, laat alles opnieuw tekenen wat het heeft gelezen.

## Eigenschappen wijzigen

Wijs een reactief attribuut toe en alles wat het leest volgt. Twee dingen worden geweigerd of gemist:

- **Toewijzen over een actieve binding werpt een exceptie op.** Maak die eerst los met `unbind()`.
- **Een collectie moet worden vervangen, niet gewijzigd**, om als veranderd te tellen: `w.items = [*w.items, "new"]`,
  nooit `w.items.append("new")`.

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

`unbind()` noemt het attribuut bij zijn declaratie (`Widget.width`, `Label.text`), niet met een string.

Een **wijkende** binding (yielding) is een standaardwaarde die een gewone toewijzing vervangt in plaats van te weigeren.
De vertaalde opschriften van opmaak zijn zo gebonden; daarom werkt `dialog.ok.text = "~S~ave"` over `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Het uiterlijk van een widget wordt geschreven met `inline_style` of `merge_style()`; zijn `style` is berekend en kan
niet worden toegewezen.

## Effecten horen in `mounted()`

Een [`effect`](../../reference/navkit/reactive.md#effect) voert een functie nu uit en opnieuw telkens wanneer wat ze
las verandert. Het verwijderen van een widget ruimt zijn effecten op, dus een widget die kan worden verwijderd en
teruggezet (elk dialoogvenster, elk venster) declareert ze in
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), dat bij elk koppelen wordt uitgevoerd. Geef alles
buiten de reactieve graaf (een timer, een proces) vrij in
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

Buiten een lopende lus roept u `settle()` uit `navigator.testing` aan tussen een wijziging en het lezen van wat een
effect heeft gedaan.

## Widgets vinden

Er is geen querytaal; de boom bestaat uit gewone attributen.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Om te bereiken | Gebruik |
|---|---|
| een kind uit de opmaak | zijn `id` als attribuut: `dialog.ok`, `field.entry` |
| de boom | `widget.children`, `widget.parent` |
| de applicatie | `widget.application` (None tot hij is aangehangen) |
| wat het toetsenbord heeft | `app.focused` |
| het dialoogvenster of menu bovenaan | `app.modal` |
| de vensters | `desktop.windows()`, `desktop.active_window` |
| de besturingselementen van een dialoogvenster | `dialog.controls()` |

`Widget.name` is waar een selector `#name` in een stylesheet op past; het is geen id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) geeft een widget het toetsenbord en antwoordt of dat lukte:
de widget moet `can_focus` hebben, zichtbaar zijn, niet uitgeschakeld, aangehangen, en binnen het bovenste
dialoogvenster als er een is. `app.focus_next()` en `app.focus_next(reverse=True)` zijn Tab en Shift+Tab.

**Verplaats de focus in dezelfde aanroep die verandert wat er getoond wordt**, nooit vanuit een effect, dat pas na de
hele batch events wordt uitgevoerd:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Een dialoogvenster of venster zegt met `first_focus`, in opmaak of als sleutelwoordargument, welk besturingselement
als eerste het toetsenbord krijgt.

## Verwijderen

`parent.remove(child)` ontkoppelt het kind en alles daaronder, voert hun `unmounting()` uit, ruimt hun effecten op en
laat de focus los als die erbinnen lag. De widget kan later opnieuw worden toegevoegd.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Vensters en dialoogvensters sluiten

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Verwijder een dialoogvenster of venster nooit met de hand uit zijn ouder: `close()` geeft ook antwoord aan wie erop
wacht en activeert het volgende venster.

## Dialoogvensters starten vanuit handlers

Een handler die op een dialoogvenster wacht (await), bevriest het programma: hij houdt de lus vast die het
dialoogvenster zou tekenen en zijn toetsen zou afleveren. Start het werk met `spawn` en keer terug:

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

`spawn` heeft een lopende applicatie nodig; het werpt een exceptie op bij een widget die er niet aan is gehangen.
