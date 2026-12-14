<!-- source: 1c0cf3dcafd1 -->
# Desktop

Il livello su cui vivono le finestre: il `TDeskTop` di Turbo Vision, senza il suo sfondo. Tiene l'ordine delle
finestre (quella in cima ha la tastiera), le numera da 1 a 9 ed esegue i comandi delle finestre: ingrandisci,
successiva, chiudi, affianca, cascata, l'elenco. Un desktop non disegna nulla da sé, quindi tra le finestre si vede
ciò che sta dietro; qui è il motivo del desktop di DOS Navigator.

![Due finestre sovrapposte su un desktop, la seconda in cima e attiva](../../en/widgets/shots/desktop.svg)

## Nel markup

Le finestre dichiarate come figlie di un desktop ci stanno fin dall'inizio, numerate in ordine; l'ultima è in cima. I
loro rettangoli sono uno stato che l'utente cambia, quindi si danno con `=`, mai con un binding.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Colloca il desktop dove le finestre possono andare, di solito a riempire la fascia tra una barra dei menu e una barra
dei tasti; la sua dimensione è collegata da chi lo colloca, e ogni finestra viene riportata al suo interno quando si
restringe.

## In Python

`open()` aggiunge una finestra in cima, le dà un numero e le dà la tastiera:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Poi, con l'applicazione in esecuzione:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Proprietà e metodi

| Nome | Che cos'è |
|---|---|
| `active_window` | La finestra in cima, che ha la tastiera; `None` su un desktop vuoto. Reattiva. |
| `open_windows` | Le finestre nell'ordine in cui sono arrivate, una tupla sostituita quando una si apre o si chiude. Reattiva: collegati a essa per elencarle. |
| `open(window)` | Mette una finestra in cima, le dà un numero e le dà la tastiera. |
| `activate(window)` | Porta in primo piano una finestra e restituisce la tastiera al controllo che l'aveva per ultimo. |
| `close_window(window)` | Toglie una finestra; viene attivata la successiva e i numeri si ricompattano. |
| `windows()` | Le finestre, dal basso verso l'alto. |
| `window_numbered(n)` | La finestra con il numero *n*, se c'è. |
| `next_window()`, `previous_window()` | Attiva la finestra successiva o precedente. |
| `tile()`, `cascade()`, `close_all()` | *Finestra > Affianca*, *Cascata* e *Chiudi tutte* di DOS Navigator. |

## Eventi e tasti

| Evento | Quando |
|---|---|
| `OpenedEvent` | È stata aperta una finestra mentre l'applicazione è in esecuzione. |
| `EmptiedEvent` | È stata chiusa l'ultima finestra. |

| Tasto | Cosa fa |
|---|---|
| Ctrl+F5 | Ridimensiona o sposta la finestra attiva |
| Alt+Z | Ingrandisce la finestra attiva |
| F9, Shift+F9 | La finestra successiva o precedente |
| Ctrl+F4 | Chiude la finestra attiva |
| Alt+0, Win+0 | L'elenco delle finestre |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | La finestra con quel numero |

I tasti arrivano al desktop dopo i figli della finestra attiva, quindi una finestra può tenerne uno per sé.

## Vedi anche

- [`Desktop` nel riferimento della libreria](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Finestre e menu](../10-windows-and-menus.md)
