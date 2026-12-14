<!-- source: 712ab3f62a2c -->
# HistoryList

L'elenco delle righe digitate prima, aperto sopra una riga di input dal pulsante `▐↓▌` che le sta accanto: `THistory`
e `THistoryWindow` di Turbo Vision. Tu posizioni il pulsante, un `History`; l'elenco, un `HistoryList`, è ciò che esso
apre. Tutti i pulsanti che nominano lo stesso `history_id` condividono un unico elenco, conservato nel database tra una
sessione e l'altra.

![Una finestra di dialogo "Find" con la sua cronologia aperta sopra la riga, il cursore sulla seconda voce](../../en/widgets/shots/history-list.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Il pulsante va subito dopo la sua riga e la nomina con `link`. Un [Field](field.md) è una didascalia, una riga e questo
pulsante in uno: `history_id: "find"` su un campo è tutto ciò che serve.

## In Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` è l'archivio che usano tutti i pulsanti: `add(id, text)` mette una riga in cima (un elenco ne tiene venti, la
più recente per prima), `entries(id)` ne rilegge uno, `remove` e `clear` dimenticano. L'elenco dell'immagine è stato
aperto da `History.open()`, come fa Down nella riga. Ha registrato prima `on_key`, il testo della riga stessa, quindi
l'elenco si apre sulla seconda voce, quella precedente.

Non serve fare altro per ricordare ciò che si digita: accettare la finestra di dialogo registra ogni riga che ha una
cronologia, e annullarla non registra nulla. Chiama `button.record()` per farlo tu stesso.

### Un elenco fisso, invece

Un pulsante a cui si dà `choices` apre quelle al posto di una cronologia: un elenco che il programma passa, come gli
utenti a cui si può assegnare un file. Non registra nulla, si apre sulla voce che la riga contiene già, e digitare vi
esegue una ricerca.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Proprietà

`History`, il pulsante:

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `link` | `None` | L'[InputLine](input-line.md) di cui ricorda e sostituisce il testo. |
| `history_id` | `""` | Quale elenco; tutti i pulsanti che nominano lo stesso id lo condividono. |
| `choices` | `[]` | Un elenco fisso da aprire al posto della cronologia, quando non è vuoto. |

`store` è l'`HistoryStore` che legge, `HISTORY` a meno che un programma non ne passi un altro. L'`HistoryList` che apre
è un [ListViewer](list-viewer.md) più largo della riga di una colonna per lato e alto otto righe, ritagliato alla
finestra di dialogo.

## Eventi e tasti

| Tasto | Cosa fa |
|---|---|
| Down nella riga, o un clic su `▐↓▌` | Registra la riga e apre l'elenco |
| Enter, un doppio clic | Mette la voce nella riga, selezionata per intero, così digitare la sostituisce |
| Esc | Chiude l'elenco; la riga resta com'era |
| Del | Dimentica la voce sotto il cursore (solo in una cronologia) |
| Digitare | Cerca in un elenco `choices`: la prima voce che comincia così |

## Vedi anche

- [`History` e `HistoryList` nel riferimento della libreria](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Il database](../12-database.md)
