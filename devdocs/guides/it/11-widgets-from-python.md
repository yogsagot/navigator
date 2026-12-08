<!-- source: 5d5c54aadec6 -->
# Widget da Python

Tutto ciò che fa il markup si può fare in Python: il markup non fa che generare Python. Questa pagina costruisce,
modifica, collega, trova, mette a fuoco e rimuove widget nel codice, e chiude con le regole che mordono.

## Costruzione

Ogni [`Widget`](../../reference/navkit/widget.md#widget) accetta la propria geometria e `parent` come argomenti con
nome. Un componente accetta anche ogni proprietà che dichiara:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Ogni figlio che il markup di un componente costruisce esiste già dopo il costruttore: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Aggiunta e posizionamento

`parent.add(child)` (o `parent=` nel costruttore) collega un widget. Aggiunto a un widget che è già sullo schermo,
viene disposto e montato subito.

Un genitore `Widget` semplice dispone i suoi figli nella propria dimensione, a meno che un lato non sia **legato da un
binding**. Per posizionare tu stesso un figlio, collegalo con un binding:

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

I figli di un componente di markup (un `Dialog`, una `Window`) mantengono ciò che ricevono: un componente non dispone
mai i suoi figli.

## Un widget tuo, eseguito senza schermo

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

- Ogni gestore `on_*` è `async def`; uno sincrono viene rifiutato quando la classe viene creata.
- Un gestore restituisce True quando ha consumato l'evento.
- Un attributo reattivo scritto in qualsiasi punto ridisegna tutto ciò che lo ha letto.

## Modificare le proprietà

Assegna un attributo reattivo e tutto ciò che lo legge lo segue. Due cose vengono rifiutate o non viste:

- **Assegnare sopra un binding attivo solleva un'eccezione.** Prima scollegalo con `unbind()`.
- **Una collezione va sostituita, non modificata**, perché conti come cambiata: `w.items = [*w.items, "new"]`, mai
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

`unbind()` indica l'attributo tramite la sua dichiarazione (`Widget.width`, `Label.text`), non con una stringa.

Un binding **cedevole** (yielding) è un valore predefinito che una semplice assegnazione sostituisce invece di essere
rifiutata. Le etichette tradotte del markup sono collegate così, ed è per questo che `dialog.ok.text = "~S~ave"`
funziona sopra `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

L'aspetto di un widget si definisce con `inline_style` o `merge_style()`; il suo `style` è calcolato e non può essere
assegnato.

## Gli effetti vanno in `mounted()`

Un [`effect`](../../reference/navkit/reactive.md#effect) esegue una funzione subito e poi di nuovo ogni volta che cambia
ciò che ha letto. Rimuovere un widget ne elimina gli effetti, quindi un widget che può essere rimosso e rimesso (ogni
finestra di dialogo, ogni finestra) li dichiara in [`mounted()`](../../reference/navkit/widget.md#widgetmounted), che
viene eseguito a ogni collegamento. Rilascia tutto ciò che sta fuori dal grafo reattivo (un timer, un processo) in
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

Fuori da un ciclo degli eventi in esecuzione, chiama `settle()` da `navigator.testing` tra una modifica e la lettura di
ciò che un effetto ha fatto.

## Trovare i widget

Non esiste un linguaggio di interrogazione; l'albero è fatto di semplici attributi.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Per raggiungere | Usa |
|---|---|
| un figlio del markup | il suo `id` come attributo: `dialog.ok`, `field.entry` |
| l'albero | `widget.children`, `widget.parent` |
| l'applicazione | `widget.application` (None finché non è collegato) |
| ciò che ha la tastiera | `app.focused` |
| il dialogo o il menu in cima | `app.modal` |
| le finestre | `desktop.windows()`, `desktop.active_window` |
| i controlli di un dialogo | `dialog.controls()` |

`Widget.name` è ciò che un selettore `#name` in un foglio di stile confronta; non è un id.

## Focus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dà la tastiera a un widget e risponde se ci è riuscito: il
widget deve avere `can_focus`, essere visibile, non disattivato, collegato, e dentro il dialogo in cima, se ce n'è uno.
`app.focus_next()` e `app.focus_next(reverse=True)` sono Tab e Shift+Tab.

**Sposta il focus nella stessa chiamata che cambia ciò che viene mostrato**, mai da un effetto, che viene eseguito
solo dopo l'intero lotto di eventi:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Un dialogo o una finestra indica quale controllo riceve per primo la tastiera con `first_focus`, nel markup o come
argomento con nome.

## Rimozione

`parent.remove(child)` smonta il figlio e tutto ciò che sta sotto di esso, esegue il loro `unmounting()`, ne elimina
gli effetti e toglie il focus se si trovava lì dentro. Il widget può essere aggiunto di nuovo in seguito.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Chiudere finestre e finestre di dialogo

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Non rimuovere mai a mano un dialogo o una finestra dal suo genitore: `close()` risponde anche a chi lo attende e
attiva la finestra successiva.

## Avviare finestre di dialogo dai gestori

Un gestore che attende un dialogo blocca il programma: occupa il ciclo degli eventi che dovrebbe disegnare il dialogo
e consegnargli i tasti. Avvia il lavoro con `spawn` e ritorna:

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

`spawn` ha bisogno di un'applicazione in esecuzione; solleva un'eccezione su un widget che non vi è collegato.
