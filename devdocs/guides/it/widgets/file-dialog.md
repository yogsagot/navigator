<!-- source: f2df04e013b9 -->
# FileDialog

Un'intera finestra di dialogo per indicare un file, digitandone il nome o scegliendolo dalla directory in cui si
trova: il `TFileDialog` di DOS Navigator. È composta da una riga del nome con una cronologia, un
[FileList](file-list.md) di directory e uno di file, un riquadro informativo, e OK, Cancel e Help. Eseguila e
risponde con il percorso completo, oppure `None`.

![La finestra di dialogo dei file che elenca la directory di un libro, con il cursore su "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Nel markup

`FileDialog` è essa stessa un componente in markup, quindi una finestra di dialogo della stessa forma è un documento
che ne deriva. I suoi figli mantengono i loro id: `target` (il [Field](field.md) del nome), `dirs` e `files` (gli
elenchi), `info` (il riquadro) e `pick`, `abandon` e `helper` (i pulsanti).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## In Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

L'esempio crea una directory propria, così che l'immagine sia la stessa ovunque. Un programma ne indica una reale:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` si attende con await da un task, mai all'interno di un gestore: un gestore la avvia con
`self.spawn(open_file(app))` ([Dialog](dialog.md) spiega perché).

Cosa fa OK dipende da ciò che dice la riga del nome, letta relativamente alla directory elencata:

- un carattere jolly (`*.txt`) elenca la directory filtrandola con esso, e la finestra di dialogo resta aperta;
- una directory viene elencata, e la finestra di dialogo resta aperta;
- un nome in una directory esistente chiude la finestra di dialogo con quel percorso;
- qualsiasi altra cosa viene segnalata, e la riga va digitata di nuovo.

L'elenco che ha la tastiera, mentre il cursore si sposta, mette la sua voce nella riga del nome e nel riquadro
informativo. Il percorso completo viene registrato nella cronologia `history_id`, così il `▐↓▌` della riga apre i
file aperti in precedenza.

## Costruttore

| Argomento keyword | Predefinito | Che cos'è |
|---|---|---|
| `title` | `"Open file"` | Il titolo della cornice. |
| `label` | `"~N~ame"` | Come si chiama la riga del nome. |
| `history_id` | `""` | La cronologia in cui viene registrato il percorso completo; il `▐↓▌` della riga la apre. |
| `directory` | quella corrente | La directory elencata per prima. |
| `wildcard` | `"*"` | Quali file vengono elencati. |
| `hidden` | `False` | Se vengono elencati i nomi che iniziano con un punto. |
| `ok_text` | `"O~K~"` | La didascalia del pulsante OK (*Open*, *Save*). |
| `unlisted` | `None` | Un luogo che questa finestra di dialogo non può elencare (l'unità di un altro programma): gli elenchi restano vuoti e la riga viene presa così come è digitata. |

Dopo la costruzione, `directory` e `wildcard` sono ciò che viene elencato e `file_name()` è la riga come percorso
completo.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Enter, o un doppio clic in un elenco | OK |
| Tab, Shift+Tab | Il controllo successivo o precedente; un elenco *Files* vuoto viene saltato |
| Left, Right | Il controllo precedente o successivo, tranne quando la riga del nome ha la tastiera |
| Down nella riga del nome | Apre la sua cronologia |
| Digitare in un elenco | Cerca in esso ([FileList](file-list.md)) |
| F1, Help | Il comando `Help`, che l'applicazione gestisce |

## Vedi anche

- [`FileDialog` nel riferimento della libreria](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
