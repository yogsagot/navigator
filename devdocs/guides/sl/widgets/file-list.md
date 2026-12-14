<!-- source: cef12f25ee01 -->
# FileList

Eden od seznamov pogovornega okna datotek, z datotekami ali z mapami: `TFileList` in `TDirectoryList` iz DOS
Navigatorja. Je [ListViewer](list-viewer.md) zapisov `FileItem`, ime mape se konča z `/`, tipkanje pa v njem išče.
Zraven sodi `FileInfoPane`, dve vrstici pod seznamoma pogovornega okna datotek, ki povesta, kje sta seznama in na čem
je kazalec.

![Mape in datoteke v dveh seznamih, informacijsko podokno pod njima opisuje „notes.md“](../../en/widgets/shots/file-list.svg)

## V oznakah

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

Seznama napolnite iz Pythona s `show(items)`, ki navaja od vrha in iskanje začne znova. Enter ali dvoklik odda
`ChosenEvent` s postavko, ki doseže polovico v Pythonu kot `on_files_chosen` in `on_dirs_chosen`. Podokno sledi
temu, kar program postavi v njegov `item`. [FileDialog](file-dialog.md) je vse to, že povezano.

## V Pythonu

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

Program pravo mapo navadno prebere s `scan(directory, wildcard, hidden)`, ki vrne obe polovici: datoteke, ki ustrezajo
nadomestnemu znaku, po imenu, in mape z `..` na prvem mestu. Čaka na disk, zato jo preberite v niti, kot to stori
`FileDialog` prek [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `items` | `[]` | Navedeni `FileItem`; napolnite ga s `show()`. |
| `search` | `""` | Kar je bilo vtipkano za iskanje po seznamu. |
| `framed`, `cursor`, `page_keys` | | Kot pri [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` je tisto, kar seznam drži in podokno prikaže.

`FileInfoPane`:

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `path` | `""` | Prva vrstica: navedena mapa in nadomestni znak. |
| `item` | `None` | Vnos, opisan v drugi vrstici: ime, velikost ali *Mapa*, datum. |
| `name_width` | `12` | Širina stolpca z imenom: najdaljše navedeno ime, vsaj dvanajst. |

Kako podokno zapiše datum, določa `FileInfoPane.stamp`, funkcija sekund (`DD-MM-YY HH:MM`, razen če jo aplikacija
na razredu zamenja).

## Dogodki in tipke

| Tipka | Kaj naredi |
|---|---|
| Tipkanje | Premik na prvi vnos, ki se tako začne, ne glede na velikost črk; črka, s katero se nič ne začne, se prezre |
| Backspace | Vzame nazaj zadnjo iskano črko |
| Up, Down, PgUp, PgDn, Home, End | Premik, kot v seznamu, in iskanje se začne znova |
| Enter, dvoklik | Odda `ChosenEvent(item)` (`on_chosen` ali `on_<id>_chosen` na staršu) |

## Glejte tudi

- [`FileList` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
