<!-- source: cef12f25ee01 -->
# FileList

En av en fildialogrutas listor, dess filer eller dess kataloger: DOS Navigators `TFileList` och `TDirectoryList`. Den
är en [ListViewer](list-viewer.md) med `FileItem`-poster, där en katalogs namn slutar med `/`, och det du skriver
söker i den. Bredvid den står `FileInfoPane`, de två raderna under en fildialogrutas listor som säger var de är och
vad markören står på.

![Kataloger och filer i två listor, med informationsrutan under dem som beskriver ”notes.md”](../../en/widgets/shots/file-list.svg)

## I märkspråket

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

Listorna fylls från Python med `show(items)`, som listar från början och startar en sökning på nytt. Enter eller ett
dubbelklick skickar `ChosenEvent` med posten, som når Python-halvan som `on_files_chosen` och `on_dirs_chosen`.
Rutan följer det som programmet lägger i dess `item`. [FileDialog](file-dialog.md) är allt detta ihopkopplat.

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

Ett program läser oftast en riktig katalog med `scan(directory, wildcard, hidden)`, som svarar med båda halvorna:
filerna som matchar jokertecknen, efter namn, och katalogerna med `..` först. Den väntar på disken, så läs den i en
tråd, som `FileDialog` gör genom [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `items` | `[]` | De `FileItem` som listas; fyll den med `show()`. |
| `search` | `""` | Det som har skrivits för att söka i listan. |
| `framed`, `cursor`, `page_keys` | | Som hos [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` är det som en lista håller och rutan visar.

`FileInfoPane`:

| Egenskap | Standard | Vad det är |
|---|---|---|
| `path` | `""` | Den första raden: katalogen och jokertecknen som listas. |
| `item` | `None` | Posten som beskrivs på den andra raden: namn, storlek eller *Katalog*, datum. |
| `name_width` | `12` | Namnkolumnens bredd: det längsta namnet som listas, minst tolv. |

Hur rutan skriver ett datum avgörs av `FileInfoPane.stamp`, en funktion av sekunderna (`DD-MM-YY HH:MM` om inte
programmet ersätter den på klassen).

## Händelser och tangenter

| Tangent | Vad den gör |
|---|---|
| Skriva | Flytta till den första posten som börjar så, oavsett skiftläge; en bokstav som ingen post börjar med ignoreras |
| Backspace | Ta tillbaka den senast sökta bokstaven |
| Up, Down, PgUp, PgDn, Home, End | Flytta, som i en lista, och starta sökningen på nytt |
| Enter, ett dubbelklick | Skicka `ChosenEvent(item)` (`on_chosen`, eller `on_<id>_chosen` på föräldern) |

## Se även

- [`FileList` i biblioteksreferensen](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
