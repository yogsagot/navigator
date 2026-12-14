<!-- source: cef12f25ee01 -->
# FileList

Viens no failu dialoga sarakstiem, tā faili vai tā direktorijas: DOS Navigator `TFileList` un `TDirectoryList`. Tas
ir [ListViewer](list-viewer.md) ar `FileItem` ierakstiem, direktorijas nosaukums beidzas ar `/`, un rakstīšana tajā
meklē. Blakus tam ir `FileInfoPane`, divas rindas zem failu dialoga sarakstiem, kas saka, kur tie ir un uz kā ir
kursors.

![Direktorijas un faili divos sarakstos, informācijas rūts zem tiem apraksta "notes.md"](../../en/widgets/shots/file-list.svg)

## Iezīmēšanā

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

Sarakstus aizpilda no Python ar `show(items)`, kas rāda no augšas un sāk meklēšanu no jauna. Enter vai dubultklikšķis
izsūta `ChosenEvent` ar vienumu, kas Python pusi sasniedz kā `on_files_chosen` un `on_dirs_chosen`. Rūts seko
tam, ko programma ieliek tās `item`. [FileDialog](file-dialog.md) ir tas viss, savienots kopā.

## Python kodā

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

Programma parasti nolasa īstu direktoriju ar `scan(directory, wildcard, hidden)`, kas atbild abas puses: failus,
kas atbilst aizstājējzīmei, pēc nosaukuma, un direktorijas ar `..` pirmo. Tas gaida uz disku, tāpēc nolasiet to
pavedienā, kā to dara `FileDialog` ar [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `items` | `[]` | Uzskaitītie `FileItem`; aizpildiet ar `show()`. |
| `search` | `""` | Kas ierakstīts, lai meklētu sarakstā. |
| `framed`, `cursor`, `page_keys` | | Kā [ListViewer](list-viewer.md) īpašības. |

`FileItem(name, is_dir, size=0, mtime=0.0)` ir tas, ko tur saraksts un rāda rūts.

`FileInfoPane`:

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `path` | `""` | Pirmā rinda: uzskaitītā direktorija un aizstājējzīme. |
| `item` | `None` | Ieraksts, aprakstīts otrajā rindā: nosaukums, izmērs vai *Direktorija*, datums. |
| `name_width` | `12` | Nosaukumu kolonnas platums: garākais uzskaitītais nosaukums, vismaz divpadsmit. |

Kā rūts raksta datumu, nosaka `FileInfoPane.stamp`, sekunžu funkcija (`DD-MM-YY HH:MM`, ja vien lietotne to
neaizstāj klasē).

## Notikumi un taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Rakstīšana | Pāriet uz pirmo ierakstu, kas tā sākas, neņemot vērā reģistru; burts, ar ko nekas nesākas, tiek ignorēts |
| Backspace | Atsauc pēdējo meklēto burtu |
| Up, Down, PgUp, PgDn, Home, End | Pārvietojas kā sarakstā un sāk meklēšanu no jauna |
| Enter, dubultklikšķis | Izsūta `ChosenEvent(item)` (`on_chosen` vai `on_<id>_chosen` vecākā) |

## Skatīt arī

- [`FileList` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
