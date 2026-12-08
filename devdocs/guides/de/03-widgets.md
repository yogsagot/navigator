<!-- source: 80b88576cd08 -->
# Widgets

Ein [`Widget`](../../reference/navkit/widget.md#widget) ist ein Rechteck in einem Baum. Es zeichnet seine eigenen
Zellen, kann die Tastatur übernehmen und erhält die Mausereignisse, die auf es zielen. Alles auf dem Bildschirm, vom
Rahmen einer Panel-Zeile bis zum ganzen Desktop, ist eines.

## Geometrie

`x`, `y`, `width` und `height` sind reaktiv und **relativ zum Elternwidget**. Die Wurzel sitzt im Ursprung des
Bildschirms.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Die Anwendung ruft bei jeder Größenänderung [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)
auf der Wurzel auf. Standardmäßig nimmt ein Widget die ganze Fläche ein und gibt sie an seine Kinder weiter, wobei es
jede Seite auslässt, die eine Bindung trägt. Deshalb **bindet ein aus Python platziertes Widget seine Seiten**, statt
sie zuzuweisen, sonst macht das erste Layout es so groß wie sein Elternwidget:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) und
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) sind Kurzformen für [Bindungen](04-reactive.md);
jede andere Form ist ein eigenes `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

In Markup wird die Geometrie als Eigenschaften und `anchors:` geschrieben, und all das ist gebunden.

## Zeichnen

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) zeichnet das Widget, aber nicht seine Kinder. Die
[`Surface`](../../reference/navkit/screen.md#surface) deckt genau das Widget ab, zeichnen Sie also ab `0, 0`; nichts
außerhalb ist erreichbar.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) füllt ein Rechteck.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) zeichnet eine
  Zeichenkette und gibt die belegten Zellen zurück.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) zeichnet eine
  Zeichenkette in mehreren Stilen, angegeben als `(text, style)`-Paare.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) zeichnet einen
  Rahmen.

**Zeichnen Sie Text mit `draw_text`/`draw_runs`, niemals Zelle für Zelle.** Sie setzen Hebräisch und Arabisch, breite
Zeichen und kombinierende Zeichen richtig und spiegeln auf einem Bildschirm von rechts nach links. Eine Beschriftung
mit einem hervorgehobenen Buchstaben ist ein einziger `draw_runs`-Aufruf:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Farben kommen aus dem Stylesheet: `self.style` für das Widget, `self.part_style("row", selected=True)` für einen
benannten Teil, den es zeichnet (siehe [Stylesheets](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) zeichnet über die Kinder, für Verzierungen,
die obenauf liegen müssen.

## Der Baum

[`add(child)`](../../reference/navkit/widget.md#widgetadd) hängt das Kind an und gibt es zurück; das letzte Kind
liegt oben. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) löst es und alles darunter.
`parent` und `children` sind, was ihr Name sagt.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Einem Kind kann sein Elternwidget auch im Konstruktor mitgegeben werden: `Label(parent=dialog)`.

## Lebenszyklus: `mounted()` und `unmounting()`

Ein Widget ist *eingehängt*, solange es im Baum einer Anwendung ist
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) wird aufgerufen, sobald es hinzukommt (Eltern zuerst);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) kurz bevor es geht (Kinder zuerst). Beide sind
gewöhnliche synchrone Methoden.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Effekte werden ebenfalls in `mounted()` erzeugt; `remove()` entsorgt sie (siehe [Reaktive Werte](04-reactive.md)).

## Fokus

Tasten gehen an [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Ein Widget, das
sie haben will, setzt `can_focus = True` und übernimmt die Tastatur mit
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) geht in der Tab-Reihenfolge weiter (sichtbare,
fokussierbare Widgets in Baumreihenfolge).

Eine Taste geht zuerst an das fokussierte Widget, dann an jeden seiner Vorfahren, bis ein Handler `True` zurückgibt.
Ist nichts fokussiert, erreicht sie nur die Wurzel.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Setzen Sie `can_focus` in `__init__` oder per Markup, niemals als einfaches Klassenattribut: Das würde das reaktive
Attribut verdecken.

## Tasten und die Maus

`on_key` erhält ein [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` ist die ganze Taste
(`"ctrl+shift+f6"`), `matches()` vergleicht mit Angaben, `char` ist der eingegebene Text, `is_printable` sagt, ob er
eingefügt werden soll.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` erhält ein [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) in **den eigenen
Koordinaten des Widgets**. Das ist jede Mausmeldung, Bewegungen und Mausrad eingeschlossen, prüfen Sie also `action`
und `button`. Ein Doppelklick kommt nach seinem Drücken als `DoubleClickEvent` (`on_double_click`) an; ein Einfügen
als `PasteEvent` (`on_paste`), das wie eine Taste dem Fokuspfad angeboten wird.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

An Befehle gebundene Tasten sind ein besseres Werkzeug als ein langes `on_key`; siehe
[Ereignisse, Befehle und Tasten](05-events-commands-keys.md).

## Modale Widgets und Overlays

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) fügt ein Widget als letztes Kind der
Wurzel hinzu, über allem anderen. Ein Widget mit `modal = True` nimmt alle Eingaben, solange es eingehängt ist: Der
Fokus bleibt in ihm, Klicks außerhalb erreichen nichts, und die eigene Tastentabelle der Anwendung tritt zurück. Wird
es entfernt, gibt es den Fokus zurück.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Dialoge, Fenster und Menüs bauen darauf auf; navmls `Dialog.execute()` legt sich selbst als Overlay darüber und
antwortet, wenn es sich schließt ([Dialoge und Steuerelemente](09-dialogs-and-controls.md)). Die Geometrie eines
Dialogs muss aus demselben Grund gebunden sein wie die des Popups hier.

## Der Cursor

Der Cursor des Terminals wird nur dort angezeigt, wo ein Widget auf dem Fokuspfad ihn anfordert.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) gibt `(x, y)` in den eigenen
Koordinaten des Widgets zurück, oder `None`. Seine Form ist die Stileigenschaft
[`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
