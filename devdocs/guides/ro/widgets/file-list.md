<!-- source: cef12f25ee01 -->
# FileList

Una dintre listele unei casete de dialog de fișiere, cea a fișierelor sau cea a directoarelor: `TFileList` și
`TDirectoryList` din DOS Navigator. Este un [ListViewer](list-viewer.md) de înregistrări `FileItem`, numele unui
director se termină cu `/`, iar tastarea caută în listă. Lângă ea stă `FileInfoPane`, cele două linii de sub listele
unei casete de dialog de fișiere, care spun unde sunt acestea și pe ce se află cursorul.

![Directoare și fișiere în două liste, cu panoul de informații de sub ele descriind „notes.md”](../../en/widgets/shots/file-list.svg)

## În marcaj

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

Listele se umplu din Python cu `show(items)`, care listează de sus și reîncepe căutarea. Enter sau un dublu clic
emite `ChosenEvent` cu elementul, care ajunge la jumătatea Python ca `on_files_chosen` și `on_dirs_chosen`. Panoul
urmează orice pune programul în `item`. [FileDialog](file-dialog.md) este toate acestea legate împreună.

## În Python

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

De obicei, un program citește un director real cu `scan(directory, wildcard, hidden)`, care răspunde cu ambele
jumătăți: fișierele care se potrivesc cu masca, după nume, și directoarele, cu `..` primul. Funcția așteaptă după
disc, deci citiți-l pe un fir de execuție (thread), cum face `FileDialog` prin
[`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `items` | `[]` | Elementele `FileItem` listate; umpleți lista cu `show()`. |
| `search` | `""` | Ce s-a tastat pentru căutarea în listă. |
| `framed`, `cursor`, `page_keys` | | Ca la [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` este ce conține o listă și ce afișează panoul.

`FileInfoPane`:

| Proprietate | Implicit | Ce este |
|---|---|---|
| `path` | `""` | Prima linie: directorul și masca listate. |
| `item` | `None` | Intrarea descrisă pe a doua linie: nume, dimensiune sau *Director*, dată. |
| `name_width` | `12` | Lățimea coloanei de nume: cel mai lung nume listat, cel puțin douăsprezece. |

Felul în care panoul scrie o dată este `FileInfoPane.stamp`, o funcție de secunde (`DD-MM-YY HH:MM`, dacă aplicația
nu o înlocuiește pe clasă).

## Evenimente și taste

| Tastă | Ce face |
|---|---|
| Tastare | Mută la prima intrare care începe astfel, indiferent de majuscule; o literă cu care nu începe nimic este ignorată |
| Backspace | Retrage ultima literă căutată |
| Up, Down, PgUp, PgDn, Home, End | Mută, ca într-o listă, și reîncepe căutarea |
| Enter, un dublu clic | Emite `ChosenEvent(item)` (`on_chosen` sau `on_<id>_chosen` pe părinte) |

## Vedeți și

- [`FileList` în referința bibliotecii](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
