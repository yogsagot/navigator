<!-- source: cef12f25ee01 -->
# FileList

En av listene i en fildialogboks, filene eller katalogene: DOS Navigators `TFileList` og `TDirectoryList`. Den er en
[ListViewer](list-viewer.md) med `FileItem`-poster, der en katalogs navn slutter på `/`, og det du skriver søker i den.
Ved siden av står `FileInfoPane`, de to linjene under listene i en fildialogboks som sier hvor de er og hva markøren
står på.

![Kataloger og filer i to lister, med inforuten under dem som beskriver «notes.md»](../../en/widgets/shots/file-list.svg)

## I markering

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

Listene fylles fra Python med `show(items)`, som lister fra toppen og starter et søk på nytt. Enter eller et
dobbeltklikk sender `ChosenEvent` med elementet, som når Python-halvdelen som `on_files_chosen` og `on_dirs_chosen`.
Ruten følger det programmet legger i `item`. [FileDialog](file-dialog.md) er alt dette koblet sammen.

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

Et program leser vanligvis en virkelig katalog med `scan(directory, wildcard, hidden)`, som svarer med begge halvdeler:
filene som passer jokertegnmønsteret, etter navn, og katalogene med `..` først. Den venter på disken, så les den på en
tråd, slik `FileDialog` gjør gjennom [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `items` | `[]` | `FileItem`-ene som listes; fyll den med `show()`. |
| `search` | `""` | Det som er skrevet for å søke i listen. |
| `framed`, `cursor`, `page_keys` | | Som hos [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` er det en liste holder og ruten viser.

`FileInfoPane`:

| Egenskap | Standard | Hva den er |
|---|---|---|
| `path` | `""` | Den første linjen: katalogen og jokertegnmønsteret som listes. |
| `item` | `None` | Oppføringen som beskrives på den andre linjen: navn, størrelse eller *Mappe*, dato. |
| `name_width` | `12` | Bredden på navnekolonnen: det lengste navnet som listes, minst tolv. |

Hvordan ruten skriver en dato er `FileInfoPane.stamp`, en funksjon av sekundene (`DD-MM-YY HH:MM` med mindre
programmet erstatter den på klassen).

## Hendelser og taster

| Tast | Hva den gjør |
|---|---|
| Skriving | Går til den første oppføringen som begynner slik, uavhengig av store og små bokstaver; en bokstav ingenting begynner med, ignoreres |
| Backspace | Tar tilbake den siste bokstaven det ble søkt etter |
| Up, Down, PgUp, PgDn, Home, End | Flytter, som i en liste, og starter søket på nytt |
| Enter, et dobbeltklikk | Sender `ChosenEvent(item)` (`on_chosen`, eller `on_<id>_chosen` på forelderen) |

## Se også

- [`FileList` i bibliotekreferansen](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
