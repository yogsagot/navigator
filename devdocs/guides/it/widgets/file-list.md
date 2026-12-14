<!-- source: cef12f25ee01 -->
# FileList

Uno degli elenchi di una finestra di dialogo dei file, i suoi file o le sue directory: `TFileList` e `TDirectoryList` di
DOS Navigator. È un [ListViewer](list-viewer.md) di record `FileItem`, con il nome di una directory che termina con `/`,
e digitare vi esegue una ricerca. Accanto c'è `FileInfoPane`, le due righe sotto gli elenchi di una finestra di dialogo
dei file che dicono dove si trovano e su cosa si trova il cursore.

![Directory e file in due elenchi, con il riquadro informativo sotto che descrive "notes.md"](../../en/widgets/shots/file-list.svg)

## Nel markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

Gli elenchi si riempiono da Python con `show(items)`, che elenca dall'inizio e ricomincia da capo la ricerca. Enter o
un doppio clic emettono `ChosenEvent` con l'elemento, che arriva alla metà Python come `on_files_chosen` e
`on_dirs_chosen`. Il riquadro segue qualunque cosa il programma metta nel suo `item`. [FileDialog](file-dialog.md) è
tutto questo già collegato.

## In Python

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

Di solito un programma legge una directory reale con `scan(directory, wildcard, hidden)`, che risponde entrambe le
metà: i file che corrispondono al carattere jolly, per nome, e le directory con `..` per prima. Attende il disco,
quindi leggila su un thread, come fa `FileDialog` tramite [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | I `FileItem` elencati; riempilo con `show()`. |
| `search` | `""` | Ciò che è stato digitato per cercare nell'elenco. |
| `framed`, `cursor`, `page_keys` | | Come quelli di [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` è ciò che un elenco contiene e il riquadro mostra.

`FileInfoPane`:

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `path` | `""` | La prima riga: la directory e il carattere jolly elencati. |
| `item` | `None` | La voce descritta sulla seconda riga: nome, dimensione o *Directory*, data. |
| `name_width` | `12` | La larghezza della colonna dei nomi: il nome più lungo elencato, almeno dodici. |

Il modo in cui il riquadro scrive una data è `FileInfoPane.stamp`, una funzione dei secondi (`DD-MM-YY HH:MM`, a meno
che l'applicazione non la sostituisca sulla classe).

## Eventi e tasti

| Tasto | Cosa fa |
|---|---|
| Digitare | Va alla prima voce che comincia così, maiuscole o minuscole; una lettera con cui non comincia nulla viene ignorata |
| Backspace | Toglie l'ultima lettera cercata |
| Up, Down, PgUp, PgDn, Home, End | Spostano, come in un elenco, e ricominciano da capo la ricerca |
| Enter, un doppio clic | Emettono `ChosenEvent(item)` (`on_chosen`, oppure `on_<id>_chosen` sul genitore) |

## Vedi anche

- [`FileList` nel riferimento della libreria](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
