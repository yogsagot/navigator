<!-- source: 5b7e60cc24ee -->
# ListViewer

Un elenco scorrevole con un cursore, dentro una cornice propria: il `TListViewer` di Turbo Vision. Disegna da sé le
sue righe, quindi una riga è un valore qualsiasi, mai un widget; una barra di scorrimento compare sulla cornice
destra non appena l'elenco è più lungo delle sue righe. [TreeView](tree-view.md), [FileList](file-list.md) e
[HistoryList](history-list.md) sono elenchi di questo tipo.

![Un elenco di schemi di colori in una finestra di dialogo, con il cursore su "nord"](../../en/widgets/shots/list-viewer.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

In una finestra di dialogo un elenco va senza cornice propria (`framed: False`), come in DOS Navigator: la cornice
della finestra di dialogo basta, e la barra di scorrimento occupa l'ultima colonna. `items` e `cursor` ricevono un
valore iniziale e non sono mai collegati con un binding: l'elenco sposta il cursore da sé, e una lista va sostituita,
non modificata sul posto, perché conti come cambiata (`schemes.items = [*schemes.items, "ember"]`).

## In Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` è la voce sotto il cursore (`schemes.selected == "nord"`), oppure `None` in un elenco vuoto.

Cosa dice una riga, le didascalie della cornice e cosa significa Enter sono metodi da ridefinire:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | Ciò che viene elencato. Riceve un valore iniziale, mai un binding; sostituiscilo per cambiarlo. |
| `cursor` | `0` | La riga su cui si trova il cursore. Riceve un valore iniziale, mai un binding. |
| `scroll` | `0` | La prima riga mostrata; segue il cursore da sola. |
| `header` | `0` | Righe riservate sotto la cornice superiore, per le intestazioni delle colonne. |
| `framed` | `True` | Se l'elenco disegna una cornice propria; se è spento, la barra di scorrimento occupa l'ultima colonna. |
| `tooltips` | `[]` | Un tooltip per voce, nell'ordine delle voci. |
| `page_keys` | `True` | Se PgUp e PgDn scorrono l'elenco di una pagina; se è spento, passano verso l'esterno (a un TabView). |
| `error` | `None` | Un messaggio mostrato al posto delle righe. |

La riga del cursore si vede solo mentre l'elenco ha la tastiera.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Up, Down | La riga precedente o successiva |
| PgUp, PgDn | Una pagina in su o in giù |
| Home, End | La prima o l'ultima riga |
| Enter | `choose()`: nulla, finché una sottoclasse non dice altrimenti |

Un clic sposta il cursore e un pulsante tenuto premuto lo trascina, scorrendo oltre i bordi; un doppio clic è
`choose()`; la rotellina scorre di tre righe.

## Vedi anche

- [`ListViewer` nel riferimento della libreria](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
