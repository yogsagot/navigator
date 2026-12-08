<!-- source: 720aa5a61f92 -->
# Eventi, comandi e tasti

L'input scende fino al widget che ha il focus; gli eventi propri di un widget risalgono da esso. Un comando è un
evento che l'utente richiede, con un tasto, un menu o un pulsante, ovunque si trovi la tastiera.

## Gli eventi e i loro gestori

Un [`Event`](../../reference/navkit/events.md#event) è una dataclass congelata. Il nome del suo gestore deriva dal nome
della classe: togli `Event`, converti il resto in snake case e anteponi `on_`.

| Evento | Gestore |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (tuo) | `on_click` |
| `MakeDirectory` (un comando) | `on_make_directory` |

Ogni gestore è `async def` e restituisce `True` quando ha gestito l'evento.

## Emettere i tuoi eventi

Dichiara l'evento, elencalo negli `emits` del widget ed emettilo con
[`emit()`](../../reference/navkit/widget.md#widgetemit). L'evento va al widget stesso, poi a ciascun antenato, poi
all'applicazione, e si ferma al primo gestore che restituisce `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Il markup collega l'evento di un figlio a un metodo tramite il suo id: `on_<id>_<event>` (vedi
[Il linguaggio `.nml`](07-nml-syntax.md)).

## Comandi

Un [`Command`](../../reference/navkit/commands.md#command) è un evento con un `title` per i menu e la barra dei tasti.
Viene emesso dal widget che ha il focus verso l'esterno, quindi **lo esegue il widget più vicino che ha il gestore**,
chiunque abbia assegnato il tasto.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Tabelle dei tasti

Il `keys` di un widget associa specifiche di tasti a comandi. Quando un tasto raggiunge un widget sul percorso del
focus, la sua tabella viene consultata prima del suo `on_key`. Le tabelle si fondono lungo la gerarchia delle classi, e
vince l'assegnazione della sottoclasse.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Le specifiche dei tasti** sono in minuscolo, con i modificatori nell'ordine `ctrl+alt+shift+super`; uno spazio è
  `space`, `+` è `plus`. Un accordo è una sequenza di tasti separati da uno spazio: `"ctrl+k b"`. Una specifica che
  non può corrispondere a nessun tasto viene rifiutata quando la classe viene creata.
- **Un comando che nessuno gestisce è disabilitato**, e il tasto di un comando disabilitato prosegue come se non fosse
  assegnato.
- **Decide il gestore più vicino.** Ridefinisci [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal)
  per dire perché no (una voce di menu o della barra dei tasti in grigio lo mostra come tooltip);
  [`enables()`](../../reference/navkit/widget.md#widgetenables) è `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) restituisce `True`/`False` per un'opzione
  attivabile, che un menu mostra con un segno di spunta; `None` per tutto il resto.
- Calcola questi valori dallo stato reattivo: i menu e la barra dei tasti li chiedono a ogni frame.

Nel markup la tabella è un blocco `keys:` sulla radice:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## La tabella dell'applicazione

`Application.keys` viene consultata prima di qualsiasi widget, per i tasti che devono funzionare ovunque, e **si fa da
parte mentre è aperta una finestra modale**. L'`on_key` dell'applicazione vede un tasto dopo quella tabella e prima dei
widget.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Eseguire un comando dal codice

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) richiede un comando come se
fosse stato premuto il suo tasto; le voci di menu e i pulsanti della barra dei tasti la chiamano.
[`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) e
[`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) rispondono a ciò che un menu deve
mostrare.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## La barra dei tasti

La barra dei tasti di Navigator si ricava dalle assegnazioni:
[`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) sono tutti i tasti che richiedono un comando dal
punto in cui si trova ora la tastiera, dal più vicino. [`key_label()`](../../reference/navkit/commands.md#key_label)
scrive un tasto per mostrarlo, e [`key_for()`](../../reference/navkit/commands.md#key_for) trova il tasto che esegue un
comando.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Così una barra dei tasti mostra *F3 View* per intero e *F4 Edit* in grigio. I tasti che un widget accetta senza una
tabella (lo Space di un elenco, le frecce di una modalità) vengono offerti alla barra dei tasti da
[`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) come coppie `(label, caption)`. Ogni suggerimento di
tasto va sulla barra dei tasti, mai nella cornice di una finestra.
