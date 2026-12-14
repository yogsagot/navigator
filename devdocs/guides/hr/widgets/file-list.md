<!-- source: cef12f25ee01 -->
# FileList

Jedan od popisa dijaloškog okvira datoteka, s njegovim datotekama ili mapama: `TFileList` i `TDirectoryList` DOS Navigatora. To je [ListViewer](list-viewer.md) zapisa `FileItem`, ime mape završava znakom `/`, a tipkanjem se u njemu pretražuje. Uz njega ide `FileInfoPane`, dva retka ispod popisa dijaloškog okvira datoteka koji kažu gdje su popisi i na čemu je pokazivač.

![Mape i datoteke u dva popisa, s informacijskim oknom ispod njih koje opisuje „notes.md“](../../en/widgets/shots/file-list.svg)

## U označavanju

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

Popisi se pune iz Pythona metodom `show(items)`, koja ih prikazuje od vrha i iznova počinje pretraživanje. Enter ili dvoklik odašilje `ChosenEvent` sa stavkom, koji do Python polovice stiže kao `on_files_chosen` i `on_dirs_chosen`. Okno prati što god program stavi u njegov `item`. [FileDialog](file-dialog.md) je sve to povezano zajedno.

## U Pythonu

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

Program obično čita stvarnu mapu funkcijom `scan(directory, wildcard, hidden)`, koja vraća obje polovice: datoteke koje odgovaraju zamjenskom znaku, po imenu, i mape s `..` na prvom mjestu. Ona čeka na disk, pa je čitajte na niti, kao što `FileDialog` čini kroz [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `items` | `[]` | Prikazani `FileItem`; napunite ga metodom `show()`. |
| `search` | `""` | Što je upisano za pretraživanje popisa. |
| `framed`, `cursor`, `page_keys` | | Kao kod [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` je ono što popis drži, a okno prikazuje.

`FileInfoPane`:

| Svojstvo | Zadano | Što je |
|---|---|---|
| `path` | `""` | Prvi redak: prikazana mapa i zamjenski znak. |
| `item` | `None` | Stavka opisana u drugom retku: ime, veličina ili *Mapa*, datum. |
| `name_width` | `12` | Širina stupca imena: najduže prikazano ime, najmanje dvanaest. |

Kako okno zapisuje datum određuje `FileInfoPane.stamp`, funkcija sekundi (`DD-MM-YY HH:MM`, osim ako je aplikacija ne zamijeni na klasi).

## Događaji i tipke

| Tipka | Što radi |
|---|---|
| Tipkanje | Prelazi na prvu stavku koja tako počinje, bez obzira na veličinu slova; slovo kojim ništa ne počinje zanemaruje se |
| Backspace | Poništava posljednje traženo slovo |
| Up, Down, PgUp, PgDn, Home, End | Pomiču, kao u popisu, i iznova počinju pretraživanje |
| Enter, dvoklik | Odašilje `ChosenEvent(item)` (`on_chosen` ili `on_<id>_chosen` na roditelju) |

## Vidi također

- [`FileList` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
