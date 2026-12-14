<!-- source: cef12f25ee01 -->
# FileList

Egy fájlpárbeszédablak egyik listája, a fájljaié vagy a könyvtáraié: a DOS Navigator `TFileList`-je és
`TDirectoryList`-je. `FileItem` rekordok [ListViewer](list-viewer.md)-je, a könyvtárak neve `/` jellel végződik, és
gépeléssel keresni lehet benne. Mellé kerül a `FileInfoPane`, a fájlpárbeszédablak listái alatti két sor, amely
megmondja, hol vannak, és min áll a kurzor.

![Könyvtárak és fájlok két listában, alattuk az információs sáv a „notes.md” fájlt írja le](../../en/widgets/shots/file-list.svg)

## A jelölőnyelvben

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

A listákat Pythonból a `show(items)` tölti fel, amely a tetejétől listáz, és elölről kezdi a keresést. Az Enter
vagy egy dupla kattintás az elemmel együtt `ChosenEvent` eseményt bocsát ki, amely a Python felet
`on_files_chosen`, illetve `on_dirs_chosen` néven éri el. Az információs sáv azt követi, amit a program az `item`
tulajdonságába tesz. A [FileDialog](file-dialog.md) mindez összekötve.

## Pythonban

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

Egy program általában a `scan(directory, wildcard, hidden)` segítségével olvas be egy valódi könyvtárat, amely
mindkét felet visszaadja: a helyettesítő mintára illeszkedő fájlokat név szerint, és a könyvtárakat, elöl a `..`
bejegyzéssel. A lemezre vár, ezért szálon olvassa, ahogy a `FileDialog` teszi a
[`Background`](../../../reference/navml/background.md#background) segítségével:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | A listázott `FileItem`-ek; a `show()` tölti fel. |
| `search` | `""` | Amit a lista kereséséhez begépeltek. |
| `framed`, `cursor`, `page_keys` | | Mint a [ListViewer](list-viewer.md) esetében. |

A `FileItem(name, is_dir, size=0, mtime=0.0)` az, amit egy lista tartalmaz, és az információs sáv megjelenít.

`FileInfoPane`:

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `path` | `""` | Az első sor: a listázott könyvtár és helyettesítő minta. |
| `item` | `None` | A második sorban leírt bejegyzés: név, méret vagy *Könyvtár*, dátum. |
| `name_width` | `12` | A névoszlop szélessége: a leghosszabb listázott név, legalább tizenkettő. |

Hogy az információs sáv hogyan írja a dátumot, azt a `FileInfoPane.stamp` dönti el, a másodpercek egy függvénye
(`DD-MM-YY HH:MM`, hacsak az alkalmazás le nem cseréli az osztályon).

## Események és billentyűk

| Billentyű | Mit csinál |
|---|---|
| Gépelés | Az első olyan bejegyzésre lép, amely így kezdődik, kis- és nagybetűtől függetlenül; egy betű, amellyel semmi sem kezdődik, figyelmen kívül marad |
| Backspace | Visszavonja az utolsó keresett betűt |
| Up, Down, PgUp, PgDn, Home, End | Mozgás, mint egy listában, és a keresés elölről kezdődik |
| Enter, dupla kattintás | `ChosenEvent(item)` eseményt bocsát ki (`on_chosen`, vagy `on_<id>_chosen` a szülőn) |

## Lásd még

- [`FileList` a könyvtári referenciában](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
