<!-- source: cef12f25ee01 -->
# FileList

En af en fildialogs lister, dens filer eller dens mapper: DOS Navigators `TFileList` og `TDirectoryList`. Den er en
[ListViewer](list-viewer.md) af `FileItem`-poster, hvor en mappes navn ender på `/`, og den søges ved at skrive. Ved
siden af den står `FileInfoPane`, de to linjer under en fildialogs lister, der siger, hvor de er, og hvad markøren
står på.

![Mapper og filer i to lister, med infofeltet under dem, der beskriver "notes.md"](../../en/widgets/shots/file-list.svg)

## I markup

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

Listerne fyldes fra Python med `show(items)`, som viser fra toppen og starter en søgning forfra. Enter eller et
dobbeltklik udsender `ChosenEvent` med posten, som når Python-halvdelen som `on_files_chosen` og `on_dirs_chosen`.
Feltet følger det, programmet lægger i dets `item`. [FileDialog](file-dialog.md) er alt dette koblet sammen.

## I Python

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

Et program læser som regel en rigtig mappe med `scan(directory, wildcard, hidden)`, som svarer med begge halvdele:
filerne, der matcher jokertegnet, efter navn, og mapperne med `..` først. Den venter på disken, så læs den på en
tråd, som `FileDialog` gør gennem [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `items` | `[]` | De viste `FileItem`s; fyld den med `show()`. |
| `search` | `""` | Hvad der er skrevet for at søge i listen. |
| `framed`, `cursor`, `page_keys` | | Som hos [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` er det, en liste holder, og feltet viser.

`FileInfoPane`:

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `path` | `""` | Den første linje: den viste mappe og det viste jokertegn. |
| `item` | `None` | Den post, der beskrives på den anden linje: navn, størrelse eller *Mappe*, dato. |
| `name_width` | `12` | Navnekolonnens bredde: det længste viste navn, mindst tolv. |

Hvordan feltet skriver en dato, er `FileInfoPane.stamp`, en funktion af sekunderne (`DD-MM-YY HH:MM`, medmindre
programmet erstatter den på klassen).

## Hændelser og taster

| Tast | Hvad den gør |
|---|---|
| At skrive | Gå til den første post, der begynder sådan, uanset store og små bogstaver; et bogstav, intet begynder med, ignoreres |
| Backspace | Tag det sidst søgte bogstav tilbage |
| Up, Down, PgUp, PgDn, Home, End | Flyt, som i en liste, og start søgningen forfra |
| Enter, et dobbeltklik | Udsend `ChosenEvent(item)` (`on_chosen`, eller `on_<id>_chosen` på forælderen) |

## Se også

- [`FileList` i biblioteksreferencen](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
