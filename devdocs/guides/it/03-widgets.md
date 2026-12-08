<!-- source: 80b88576cd08 -->
# Widget

Un [`Widget`](../../reference/navkit/widget.md#widget) è un rettangolo in un albero. Disegna le proprie celle, può
prendere la tastiera e riceve gli eventi del mouse diretti a lui. Tutto ciò che è sullo schermo, dalla cornice di
una riga del pannello all'intero desktop, è un widget.

## Geometria

`x`, `y`, `width` e `height` sono reattivi e **relativi al genitore**. La radice sta nell'origine dello schermo.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

L'applicazione chiama [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) sulla radice a ogni
ridimensionamento. Per impostazione predefinita un widget occupa tutta l'area e la passa ai figli, girando attorno a
ogni lato che ha un binding. Quindi **un widget posizionato da Python collega i propri lati** invece di assegnarli,
altrimenti il primo layout lo rende grande quanto il genitore:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) e
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) sono scorciatoie per i [binding](04-reactive.md);
qualsiasi altra forma è un `bind()` scritto da te:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Nel markup la geometria si scrive come proprietà e `anchors:`, ed è tutta collegata.

## Disegno

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) disegna il widget ma non i suoi figli. La
[`Surface`](../../reference/navkit/screen.md#surface) copre esattamente il widget, quindi disegna a partire da
`0, 0`; nulla di esterno è raggiungibile.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) riempie un rettangolo.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) disegna una stringa
  e restituisce le celle usate.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) disegna una stringa in più
  stili, dati come coppie `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) disegna una
  cornice.

**Disegna il testo con `draw_text`/`draw_runs`, mai una cella alla volta.** Dispongono l'ebraico e l'arabo, i
caratteri larghi e i segni combinanti, e si specchiano su uno schermo da destra a sinistra. Una didascalia con una
lettera evidenziata è una sola chiamata a `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

I colori vengono dal foglio di stile: `self.style` per il widget, `self.part_style("row", selected=True)` per una
parte con nome che il widget disegna (vedi [Fogli di stile](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) disegna sopra i figli, per le decorazioni che
devono stare in primo piano.

## L'albero

[`add(child)`](../../reference/navkit/widget.md#widgetadd) aggiunge il figlio in fondo e lo restituisce; l'ultimo
figlio sta sopra gli altri. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) lo stacca insieme a
tutto ciò che gli sta sotto. `parent` e `children` sono ciò che dicono.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

A un figlio si può anche dare il genitore nel costruttore: `Label(parent=dialog)`.

## Ciclo di vita: `mounted()` e `unmounting()`

Un widget è *montato* finché si trova nell'albero di un'applicazione
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) viene chiamato quando vi entra (prima i genitori);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) subito prima che ne esca (prima i figli).
Entrambi sono semplici metodi sincroni.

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

Anche gli effetti si creano in `mounted()`; `remove()` li elimina (vedi [Valori reattivi](04-reactive.md)).

## Focus

I tasti vanno ad [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Un widget che li
vuole imposta `can_focus = True` e prende la tastiera con [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) si sposta lungo l'ordine di tabulazione (i
widget visibili e in grado di ricevere il focus, nell'ordine dell'albero).

Un tasto va prima al widget che ha il focus, poi a ciascuno dei suoi antenati, finché un gestore non restituisce
`True`. Se nulla ha il focus, arriva soltanto alla radice.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Imposta `can_focus` in `__init__` o nel markup, mai come semplice attributo di classe: nasconderebbe quello
reattivo.

## Tasti e mouse

`on_key` riceve un [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` è il tasto completo
(`"ctrl+shift+f6"`), `matches()` lo confronta con delle specifiche, `char` è il testo digitato, `is_printable` dice
se va inserito.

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

`on_mouse_click` riceve un [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) nelle **coordinate
del widget stesso**. Riceve ogni segnalazione del mouse, movimenti e rotella compresi, quindi controlla `action` e
`button`. Un doppio clic arriva come `DoubleClickEvent` (`on_double_click`) dopo la sua pressione; un incolla come
`PasteEvent` (`on_paste`), offerto al percorso del focus come un tasto.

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

I tasti collegati ai comandi sono uno strumento migliore di un lungo `on_key`; vedi
[Eventi, comandi e tasti](05-events-commands-keys.md).

## Widget modali e overlay

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) aggiunge un widget come ultimo
figlio della radice, sopra tutto il resto. Un widget con `modal = True` prende tutto l'input finché è montato: il
focus resta al suo interno, i clic all'esterno non raggiungono nulla e la tabella dei tasti dell'applicazione stessa
si fa da parte. Rimuoverlo restituisce il focus.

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

Finestre di dialogo, finestre e menu sono costruiti su questo; `Dialog.execute()` di navml si sovrappone da sé come
overlay e risponde quando si chiude ([Finestre di dialogo e controlli](09-dialogs-and-controls.md)). La geometria di
una finestra di dialogo deve essere collegata per lo stesso motivo di quella del popup qui sopra.

## Il cursore

Il cursore del terminale viene mostrato soltanto dove lo chiede un widget sul percorso del focus.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) restituisce `(x, y)` nelle coordinate
del widget stesso, oppure `None`. La sua forma è la proprietà di stile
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
