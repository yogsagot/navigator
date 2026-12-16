<!-- source: cef12f25ee01 -->
# FileList

Faýl dialog penjiresiniň sanawlarynyň biri, faýllary ýa-da bukjalary: DOS Navigator-yň `TFileList` we `TDirectoryList`-i. Ol `FileItem` ýazgylaryndan ybarat [ListViewer](list-viewer.md)-dyr, bukjanyň ady `/` bilen gutarýar, ýazmak bolsa onuň içinden gözleýär. Onuň ýanynda `FileInfoPane` durýar: faýl dialog penjiresiniň sanawlarynyň aşagyndaky, olaryň nirededigini we kursoryň nämäniň üstündedigini aýdýan iki setir.

![Iki sanawdaky bukjalar we faýllar, olaryň aşagyndaky maglumat paneli «notes.md»-ni beýan edýär](../../en/widgets/shots/file-list.svg)

## Belgilemede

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

Sanawlar Python-dan `show(items)` bilen doldurylýar, ol ýokardan başlap sanaýar we gözlegi täzeden başlaýar. Enter ýa-da iki gezek basmak elementi bilen `ChosenEvent` iberýär, ol Python ýarymyna `on_files_chosen` we `on_dirs_chosen` bolup ýetýär. Panel programmanyň onuň `item`-ine näme goýsa, şony yzarlaýar. [FileDialog](file-dialog.md) bularyň hemmesiniň birleşdirilen görnüşidir.

## Python-da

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

Programma adatça hakyky bukjany `scan(directory, wildcard, hidden)` bilen okaýar, ol iki ýarymy hem jogap berýär: çalyşýan nyşana gabat gelýän faýllary ady boýunça we bukjalary, `..` birinji bolup. Ol diske garaşýar, şonuň üçin ony akymda okaň, `FileDialog`-yň [`Background`](../../../reference/navml/background.md#background) arkaly edişi ýaly:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `items` | `[]` | Sanalan `FileItem`-ler; ony `show()` bilen dolduryň. |
| `search` | `""` | Sanawy gözlemek üçin ýazylan zat. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)-yňky ýaly. |

`FileItem(name, is_dir, size=0, mtime=0.0)` sanawyň saklaýan we paneliň görkezýän zadydyr.

`FileInfoPane`:

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `path` | `""` | Birinji setir: sanalan bukja we çalyşýan nyşan. |
| `item` | `None` | Ikinji setirde beýan edilýän ýazgy: ady, ölçegi ýa-da *Bukja*, senesi. |
| `name_width` | `12` | At sütüniniň ini: sanalan iň uzyn at, iň az on iki. |

Paneliň senäni nähili ýazýandygy `FileInfoPane.stamp`-dyr, sekuntlaryň funksiýasy (programma ony klasda çalyşmasa, `DD-MM-YY HH:MM`).

## Wakalar we düwmeler

| Düwme | Näme edýär |
|---|---|
| Ýazmak | Şeýle başlanýan birinji ýazga geçýär, harplaryň uly-kiçiligine garamazdan; hiç bir ýazgynyň başlanmaýan harpy hasaba alynmaýar |
| Backspace | Gözlenen soňky harpy yzyna alýar |
| Up, Down, PgUp, PgDn, Home, End | Sanawdaky ýaly hereket edýär we gözlegi täzeden başlaýar |
| Enter, iki gezek basmak | `ChosenEvent(item)` iberýär (`on_chosen` ýa-da ene widjetde `on_<id>_chosen`) |

## Şeýle hem serediň

- [`FileList` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
