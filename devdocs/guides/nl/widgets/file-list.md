<!-- source: cef12f25ee01 -->
# FileList

Een van de lijsten van een bestandsdialoogvenster, met zijn bestanden of zijn mappen: de `TFileList` en
`TDirectoryList` van DOS Navigator. Het is een [ListViewer](list-viewer.md) van `FileItem`-records, waarbij de naam
van een map eindigt op `/`, en typen doorzoekt hem. Ernaast staat `FileInfoPane`, de twee regels onder de lijsten van
een bestandsdialoogvenster die zeggen waar ze zijn en waar de cursor op staat.

![Mappen en bestanden in twee lijsten, met het infopaneel eronder dat "notes.md" beschrijft](../../en/widgets/shots/file-list.svg)

## In opmaak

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

De lijsten worden vanuit Python gevuld met `show(items)`, dat vanaf de bovenkant opsomt en een zoekopdracht opnieuw
begint. Enter of een dubbelklik zendt `ChosenEvent` met het item uit, dat de Python-helft bereikt als
`on_files_chosen` en `on_dirs_chosen`. Het paneel volgt wat het programma in zijn `item` zet.
[FileDialog](file-dialog.md) is dit alles, aan elkaar gekoppeld.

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

Een programma leest meestal een echte map met `scan(directory, wildcard, hidden)`, dat beide helften teruggeeft: de
bestanden die bij het jokerteken passen, op naam, en de mappen met `..` voorop. Het wacht op de schijf, dus lees het
op een thread, zoals `FileDialog` doet via [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `items` | `[]` | De opgesomde `FileItem`s; vul ze met `show()`. |
| `search` | `""` | Wat er getypt is om de lijst te doorzoeken. |
| `framed`, `cursor`, `page_keys` | | Zoals die van [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` is wat een lijst bevat en het paneel toont.

`FileInfoPane`:

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `path` | `""` | De eerste regel: de opgesomde map en het jokerteken. |
| `item` | `None` | Het item dat op de tweede regel beschreven wordt: naam, grootte of *Map*, datum. |
| `name_width` | `12` | De breedte van de naamkolom: de langste opgesomde naam, minstens twaalf. |

Hoe het paneel een datum schrijft, is `FileInfoPane.stamp`, een functie van de seconden (`DD-MM-YY HH:MM`, tenzij de
applicatie hem op de klasse vervangt).

## Events en toetsen

| Toets | Wat het doet |
|---|---|
| Typen | Gaat naar het eerste item dat zo begint, ongeacht hoofdletters; een letter waarmee niets begint wordt genegeerd |
| Backspace | Neemt de laatst gezochte letter terug |
| Up, Down, PgUp, PgDn, Home, End | Verplaatsen, zoals in een lijst, en beginnen de zoekopdracht opnieuw |
| Enter, een dubbelklik | Zendt `ChosenEvent(item)` uit (`on_chosen`, of `on_<id>_chosen` op de ouder) |

## Zie ook

- [`FileList` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
