<!-- source: 7ab097e11283 -->
# Window

Una finestra con cornice su un [Desktop](desktop.md) che l'utente può trascinare, ridimensionare, ingrandire e
chiudere: il `TWindow` di Turbo Vision. Le finestre si sovrappongono; quella in cima è attiva e ha la tastiera.

![Una finestra intitolata "Bookmarks" che contiene un elenco](../../en/widgets/shots/window.svg)

## Nel markup

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Il rettangolo è stato: un trascinamento, un ridimensionamento e un ingrandimento assegnano `x`, `y`, `width` e
`height`, quindi dai loro dei valori iniziali con `=`, mai un binding.

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Una finestra si mostra aprendola su un desktop, che la numera, la mette in cima e le dà la tastiera:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `title` | `""` | Mostrato centrato sul bordo superiore. |
| `number` | `0` | Il suo posto in Win+1 .. Win+9 e nella striscia delle finestre; glielo dà il desktop. |
| `closable` | `True` | Se l'icona `[■]` viene disegnata e la chiude. |
| `zoomable` | `True` | Se l'icona `[↑]` viene disegnata e un doppio clic sul titolo la ingrandisce. |
| `resizable` | `True` | Se l'angolo in basso a destra è una maniglia. |
| `tileable` | `True` | Se *Finestra > Affianca* e *Cascata* la dispongono. |
| `min_width`, `min_height` | `16`, `6` | Il minimo a cui la può portare un ridimensionamento. |
| `zoomed` | `False` | Se riempie l'intero desktop; si commuta con `toggle_zoom()`, mai collegato. |
| `first_focus` | `None` | Il controllo a cui va la tastiera ogni volta che diventa attiva. |
| `local_menu` | `None` | Il menu che un clic destro o Shift+F10 apre sopra di essa; vedi [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Ciò che F1 mostra mentre è attiva. |

Una finestra con qualcosa da perdere risponde `True` da `must_ask()` e chiede in `ask_to_close()`; l'icona di chiusura,
Ctrl+F4, *Chiudi tutte* e l'uscita passano da questi.

## Tasti

I tasti del desktop agiscono sulla finestra attiva:

| Tasto | Cosa fa |
|---|---|
| Ctrl+F5 | Dimensione e spostamento: le frecce spostano, Shift+frecce ridimensionano, Enter conferma, Esc annulla |
| Alt+Z | Ingrandisce, o torna indietro |
| F9, Shift+F9 | La finestra successiva o precedente |
| Ctrl+F4 | Chiude |
| Alt+0 | L'elenco delle finestre ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | La finestra con quel numero |

Un trascinamento sul titolo la sposta, un trascinamento sulla maniglia la ridimensiona, un clic su `[■]` la chiude.

## Vedi anche

- [`Window` nel riferimento della libreria](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Finestre e menu](../10-windows-and-menus.md)
