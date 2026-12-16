<!-- source: cef12f25ee01 -->
# FileList

Vīns nu failu dialoga sarokstu, juo faili voi juo direktorejis: DOS Navigator `TFileList` i `TDirectoryList`. Tys ir
[ListViewer](list-viewer.md) ar `FileItem` īrokstim, direktorejis vuords beidzās ar `/`, i raksteišona tymā meklej.
Blokus jam īt `FileInfoPane`, divys rindys zam failu dialoga sarokstu, kurys soka, kur jī ir i iz kuo ir kursors.

![Direktorejis i faili divuos sarokstuos, zam jim informacejis rūts, kas aproksta "notes.md"](../../en/widgets/shots/file-list.svg)

## Īzeimēšonā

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

Sarokstus aizpylda nu Python ar `show(items)`, kas saroksta nu augšys i meklēšonu suoc nu jauna. Enter voi
dubultklikšķs izsyuta `ChosenEvent` ar elementu, kas Python pusi sasnīdz kai `on_files_chosen` i `on_dirs_chosen`.
Rūts sekoj tam, kū programa īlik juos `item`. [FileDialog](file-dialog.md) ir vyss itys, sasaisteits kūpā.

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

Programa parostai nūlosa eistu direktoreju ar `scan(directory, wildcard, hidden)`, kas atbiļd obejuos pusis: failus,
kas atbylst aizvītuotuojzeimei, piec vuorda, i direktorejis ar `..` pyrmuo. Jis gaida iz diska, tuopēc nūlaseit jū
pavadīnā, kai tū dora `FileDialog` ar [`Background`](../../../reference/navml/background.md#background) paleidzeibu:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `items` | `[]` | Sarokstā ruodeitī `FileItem`; aizpyldeit ar `show()`. |
| `search` | `""` | Kas īroksteits, kab meklētu sarokstā. |
| `framed`, `cursor`, `page_keys` | | Kai [ListViewer](list-viewer.md) eipašeibys. |

`FileItem(name, is_dir, size=0, mtime=0.0)` ir tys, kū tur saroksts i ruoda rūts.

`FileInfoPane`:

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `path` | `""` | Pyrmuo rinda: saroksteituo direktoreja i aizvītuotuojzeime. |
| `item` | `None` | Īroksts, kū aproksta ūtrā rinda: vuords, lelums voi *Direktoreja*, datums. |
| `name_width` | `12` | Vuordu kolonys plotums: garuokais saroksteitais vuords, vysmoz divpadsmit. |

Kai rūts roksta datumu, nūsoka `FileInfoPane.stamp`, sekunžu funkceja (`DD-MM-YY HH:MM`, ka lītuotne jū klasē
naaizstoj).

## Nūtykumi i tausteni

| Tausteņs | Kū dora |
|---|---|
| Raksteišona | Puorīt iz pyrmū īrokstu, kas tai suocās, lelajim voi mozajim burtim; burts, ar kū nikas nasuocās, teik ignorāts |
| Backspace | Atjimt pādejū meklātū burtu |
| Up, Down, PgUp, PgDn, Home, End | Puorvītuot kai sarokstā i suokt meklēšonu nu jauna |
| Enter, dubultklikšķs | Izsyuteit `ChosenEvent(item)` (`on_chosen` voi `on_<id>_chosen` vacuokā) |

## Verīs ari

- [`FileList` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
