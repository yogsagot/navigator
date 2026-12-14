<!-- source: cef12f25ee01 -->
# FileList

Una de les llistes d'un diàleg de fitxers, la dels fitxers o la dels directoris: el `TFileList` i el `TDirectoryList`
de DOS Navigator. És un [ListViewer](list-viewer.md) de registres `FileItem`, on el nom d'un directori acaba en `/`, i
escriure-hi fa una cerca. Al costat va `FileInfoPane`, les dues línies sota les llistes d'un diàleg de fitxers que
diuen on són i sobre què és el cursor.

![Directoris i fitxers en dues llistes, amb la subfinestra d'informació a sota que descriu «notes.md»](../../en/widgets/shots/file-list.svg)

## En marcatge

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

Les llistes s'omplen des de Python amb `show(items)`, que llista des de dalt i torna a començar la cerca. Enter o un
doble clic emeten `ChosenEvent` amb l'element, que arriba a la meitat de Python com a `on_files_chosen` i
`on_dirs_chosen`. La subfinestra segueix el que el programa posi al seu `item`. [FileDialog](file-dialog.md) és tot això ja
connectat.

## En Python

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

Normalment un programa llegeix un directori real amb `scan(directory, wildcard, hidden)`, que respon les dues meitats:
els fitxers que coincideixen amb el comodí, per nom, i els directoris amb `..` al principi. Espera el disc, així que
llegiu-lo en un fil, com fa `FileDialog` a través de [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `items` | `[]` | Els `FileItem` llistats; ompliu-la amb `show()`. |
| `search` | `""` | El que s'ha escrit per cercar a la llista. |
| `framed`, `cursor`, `page_keys` | | Com les de [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` és el que conté una llista i mostra la subfinestra.

`FileInfoPane`:

| Propietat | Per defecte | Què és |
|---|---|---|
| `path` | `""` | La primera línia: el directori i el comodí llistats. |
| `item` | `None` | L'entrada descrita a la segona línia: nom, mida o *Directori*, data. |
| `name_width` | `12` | L'amplada de la columna del nom: el nom més llarg llistat, com a mínim dotze. |

Com escriu la subfinestra una data ho decideix `FileInfoPane.stamp`, una funció dels segons (`DD-MM-YY HH:MM` tret que
l'aplicació la substitueixi a la classe).

## Esdeveniments i tecles

| Tecla | Què fa |
|---|---|
| Escriure | Va a la primera entrada que comença així, sense distingir majúscules; una lletra amb què no comença res s'ignora |
| Backspace | Desfà l'última lletra cercada |
| Up, Down, PgUp, PgDn, Home, End | Es mou, com en una llista, i torna a començar la cerca |
| Enter, un doble clic | Emet `ChosenEvent(item)` (`on_chosen`, o `on_<id>_chosen` al pare) |

## Vegeu també

- [`FileList` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
