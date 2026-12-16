<!-- source: cef12f25ee01 -->
# FileList

Njëra nga listat e një kutie dialogu skedarësh, ajo e skedarëve ose ajo e dosjeve: `TFileList` dhe `TDirectoryList`
të DOS Navigator-it. Është një [ListViewer](list-viewer.md) me regjistrime `FileItem`, ku emri i një dosjeje mbaron me
`/`, dhe shtypja kërkon në të. Pranë saj shkon `FileInfoPane`, dy rreshtat nën listat e një kutie dialogu skedarësh që
tregojnë ku ndodhen dhe mbi çfarë është kursori.

![Dosje dhe skedarë në dy lista, me panelin e informacionit poshtë tyre që përshkruan «notes.md»](../../en/widgets/shots/file-list.svg)

## Në shënjim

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

Listat mbushen nga Python me `show(items)`, që liston nga maja dhe e nis kërkimin nga e para. Enter ose një klikim i
dyfishtë lëshon `ChosenEvent` me elementin, që arrin te gjysma në Python si `on_files_chosen` dhe `on_dirs_chosen`.
Paneli ndjek çfarëdo që programi vendos në `item`-in e tij. [FileDialog](file-dialog.md) është e gjithë kjo e lidhur
bashkë.

## Në Python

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

Zakonisht një program lexon një dosje të vërtetë me `scan(directory, wildcard, hidden)`, që i përgjigjet të dy
gjysmave: skedarët që përputhen me maskën (wildcard), sipas emrit, dhe dosjet me `..` në krye. Ai pret diskun,
ndaj lexojeni në një fill, siç bën `FileDialog` përmes [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `items` | `[]` | `FileItem`-et e listuara; mbusheni me `show()`. |
| `search` | `""` | Çfarë është shtypur për të kërkuar në listë. |
| `framed`, `cursor`, `page_keys` | | Si te [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` është ajo që mban një listë dhe shfaq paneli.

`FileInfoPane`:

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `path` | `""` | Rreshti i parë: dosja dhe maska e listuar. |
| `item` | `None` | Elementi i përshkruar në rreshtin e dytë: emri, madhësia ose *Dosje*, data. |
| `name_width` | `12` | Gjerësia e kolonës së emrit: emri më i gjatë i listuar, të paktën dymbëdhjetë. |

Si e shkruan paneli një datë e përcakton `FileInfoPane.stamp`, një funksion i sekondave (`DD-MM-YY HH:MM`, përveç
kur aplikacioni e zëvendëson në klasë).

## Ngjarjet dhe tastet

| Tasti | Çfarë bën |
|---|---|
| Shtypja | Kalon te elementi i parë që fillon kështu, pa dallim shkronjash të mëdha e të vogla; një shkronjë me të cilën nuk fillon asgjë shpërfillet |
| Backspace | Heq shkronjën e fundit të kërkuar |
| Up, Down, PgUp, PgDn, Home, End | Lëvizin, si në një listë, dhe e nisin kërkimin nga e para |
| Enter, një klikim i dyfishtë | Lëshojnë `ChosenEvent(item)` (`on_chosen`, ose `on_<id>_chosen` te prindi) |

## Shihni edhe

- [`FileList` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
