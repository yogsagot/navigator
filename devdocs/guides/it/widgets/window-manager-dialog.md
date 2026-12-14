<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Finestra > Elenco* (Alt+0): la *Gestione finestre* di DOS Navigator. Elenca le finestre di un
[Desktop](desktop.md), dalla più in alto, in un [WindowList](window-list.md); OK risponde con la finestra sotto il
cursore, Close chiude quella finestra e resta aperta finché ne rimangono.

![La Gestione finestre che elenca tre finestre](../../en/widgets/shots/window-manager-dialog.svg)

Il desktop la apre da sé per il comando `WindowManager` (Alt+0, Win+0) e porta in primo piano la finestra scelta,
quindi a un'applicazione di solito non serve altro che il tasto.

## Nel markup

Un documento ne deriva per cambiare ciò che dice o la pagina della guida che chiede il suo pulsante Help; nella metà
scritta a mano l'elenco è `windows` e i pulsanti sono `pick`, `shut`, `abandon` e `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## In Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Eseguila come qualsiasi finestra di dialogo, da un task avviato dal gestore, senza mai attenderla con await dentro
il gestore:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Proprietà

| Nome | Che cos'è |
|---|---|
| `desktop` | Il desktop di cui vengono elencate le finestre; l'argomento del costruttore. |
| `windows` | Il [WindowList](window-list.md). |
| `refresh()` | Elenca di nuovo le finestre visibili del desktop, dalla più in alto. |
| `accept()` | La finestra sotto il cursore: la risposta della finestra di dialogo. |
| `close_selected()` | Chiude la finestra sotto il cursore, chiedendo prima se deve. |

È un [Dialog](dialog.md) di 70 per 14, con ogni rettangolo dell'originale. Close è in grigio finché la finestra sotto
il cursore non è `closable`, e la finestra di dialogo si chiude quando si chiude l'ultima finestra.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Enter, Alt+K | Risponde con la finestra sotto il cursore |
| Alt+L | Chiude quella finestra |
| 1 .. 9 | Risponde con la finestra di quel numero |
| Esc | Annulla |
| Alt+H | Guida: il comando `Help` dell'applicazione |

## Vedi anche

- [`WindowManagerDialog` nel riferimento della libreria](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Finestre e menu](../10-windows-and-menus.md)
