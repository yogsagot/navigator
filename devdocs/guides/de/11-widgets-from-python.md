<!-- source: 5d5c54aadec6 -->
# Widgets aus Python

Alles, was Markup kann, geht auch in Python: Markup erzeugt nur Python. Diese Seite baut, ändert, bindet, findet,
fokussiert und entfernt Widgets im Code und schließt mit den Regeln, an denen man sich stößt.

## Erzeugen

Jedes [`Widget`](../../reference/navkit/widget.md#widget) nimmt seine Geometrie und `parent` als Schlüsselwortargumente.
Eine Komponente nimmt außerdem jede Eigenschaft, die sie deklariert:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Jedes Kind, das das Markup einer Komponente baut, ist nach dem Konstruktor schon da: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Hinzufügen und Platzierung

`parent.add(child)` (oder `parent=` im Konstruktor) hängt ein Widget an. Wird es einem Widget hinzugefügt, das schon auf
dem Bildschirm ist, wird es sofort angeordnet und eingehängt.

Ein einfaches `Widget` als Elternteil ordnet seine Kinder in seiner eigenen Größe an, sofern nicht eine Seite
**gebunden** ist. Um ein Kind selbst zu platzieren, binden Sie es:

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

Die Kinder einer Markup-Komponente (eines `Dialog`, eines `Window`) behalten, was sie bekommen: Eine Komponente ordnet
ihre Kinder nie an.

## Ein eigenes Widget, headless ausgeführt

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

- Jeder `on_*`-Handler ist `async def`; ein synchroner wird abgelehnt, wenn die Klasse erstellt wird.
- Ein Handler gibt True zurück, wenn er das Ereignis verbraucht hat.
- Ein reaktives Attribut, das irgendwo geschrieben wird, zeichnet alles neu, was es gelesen hat.

## Eigenschaften ändern

Weisen Sie einem reaktiven Attribut etwas zu, und alles, was es liest, folgt. Zwei Dinge werden abgelehnt oder
übersehen:

- **Eine Zuweisung über eine aktive Bindung löst eine Ausnahme aus.** Lösen Sie die Bindung zuerst mit `unbind()`.
- **Eine Sammlung muss ersetzt, nicht verändert werden**, damit sie als geändert gilt:
  `w.items = [*w.items, "new"]`, nie `w.items.append("new")`.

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

`unbind()` nennt das Attribut über seine Deklaration (`Widget.width`, `Label.text`), nicht über eine Zeichenkette.

Eine **nachgebende** (yielding) Bindung ist ein Standardwert, den eine einfache Zuweisung ersetzt, statt sie
abzulehnen. Die übersetzten Beschriftungen des Markups sind so gebunden; deshalb funktioniert
`dialog.ok.text = "~S~ave"` über `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Das Aussehen eines Widgets wird mit `inline_style` oder `merge_style()` festgelegt; sein `style` ist berechnet und kann
nicht zugewiesen werden.

## Effekte gehören in `mounted()`

Ein [`effect`](../../reference/navkit/reactive.md#effect) führt eine Funktion jetzt aus und erneut, sobald sich ändert,
was sie gelesen hat. Das Entfernen eines Widgets verwirft seine Effekte; ein Widget, das entfernt und wieder eingesetzt
werden kann (jeder Dialog, jedes Fenster), deklariert sie daher in
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), das bei jedem Anhängen läuft. Geben Sie alles außerhalb
des reaktiven Graphen (einen Timer, einen Prozess) in
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) frei.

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

Außerhalb einer laufenden Schleife rufen Sie `settle()` aus `navigator.testing` zwischen einer Änderung und dem Lesen
dessen auf, was ein Effekt getan hat.

## Widgets finden

Es gibt keine Abfragesprache; der Baum besteht aus einfachen Attributen.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Um zu erreichen | Verwenden Sie |
|---|---|
| ein Kind aus dem Markup | seine `id` als Attribut: `dialog.ok`, `field.entry` |
| den Baum | `widget.children`, `widget.parent` |
| die Anwendung | `widget.application` (None, bis angehängt) |
| was die Tastatur hat | `app.focused` |
| den Dialog oder das Menü obenauf | `app.modal` |
| die Fenster | `desktop.windows()`, `desktop.active_window` |
| die Steuerelemente eines Dialogs | `dialog.controls()` |

`Widget.name` ist das, was ein `#name`-Selektor in einem Stylesheet trifft; es ist keine Id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) gibt einem Widget die Tastatur und antwortet, ob das ging: Es
muss `can_focus` haben, sichtbar, nicht deaktiviert und angehängt sein und, falls es einen gibt, im obersten Dialog
liegen. `app.focus_next()` und `app.focus_next(reverse=True)` sind Tab und Shift+Tab.

**Verschieben Sie den Fokus im selben Aufruf, der ändert, was angezeigt wird**, nie aus einem Effekt, der erst nach dem
ganzen Stapel von Ereignissen läuft:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Ein Dialog oder Fenster sagt mit `first_focus`, im Markup oder als Schlüsselwortargument, welches Steuerelement die
Tastatur zuerst bekommt.

## Entfernen

`parent.remove(child)` hängt das Kind und alles darunter aus, führt ihr `unmounting()` aus, verwirft ihre Effekte und
nimmt den Fokus weg, wenn er darin lag. Das Widget kann später wieder hinzugefügt werden.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Fenster und Dialoge schließen

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Entfernen Sie einen Dialog oder ein Fenster nie von Hand aus seinem Elternteil: `close()` antwortet auch dem, der darauf
wartet, und aktiviert das nächste Fenster.

## Dialoge aus Handlern starten

Ein Handler, der mit `await` auf einen Dialog wartet, friert das Programm ein: Er hält die Schleife, die den Dialog
zeichnen und ihm seine Tasten zustellen würde. Starten Sie die Arbeit mit `spawn` und kehren Sie zurück:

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

`spawn` braucht eine laufende Anwendung; auf einem Widget, das an keine angehängt ist, löst es eine Ausnahme aus.
