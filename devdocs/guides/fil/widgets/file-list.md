<!-- source: cef12f25ee01 -->
# FileList

Isa sa mga listahan ng file dialog, ang mga file nito o ang mga direktoryo nito: ang `TFileList` at `TDirectoryList`
ng DOS Navigator. Isa itong [ListViewer](list-viewer.md) ng mga record na `FileItem`, nagtatapos sa `/` ang pangalan
ng direktoryo, at hinahanap ito ng pagta-type. Katabi nito ang `FileInfoPane`, ang dalawang linya sa ilalim ng mga
listahan ng file dialog na nagsasabi kung nasaan ang mga ito at kung ano ang nasa ilalim ng cursor.

![Mga direktoryo at file sa dalawang listahan, inilalarawan ng info pane sa ilalim nila ang "notes.md"](../../en/widgets/shots/file-list.svg)

## Sa markup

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

Pinupuno ang mga listahan mula sa Python sa pamamagitan ng `show(items)`, na naglilista mula sa itaas at nagsisimula
ng paghahanap mula sa simula. Ini-emit ng Enter o ng pag-double-click ang `ChosenEvent` kasama ang item, na umaabot sa
kalahating Python bilang `on_files_chosen` at `on_dirs_chosen`. Sinusundan ng pane ang anumang ilagay ng programa sa
`item` nito. Ang [FileDialog](file-dialog.md) ay ang lahat ng ito na pinagkabit-kabit na.

## Sa Python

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

Karaniwang binabasa ng programa ang tunay na direktoryo sa pamamagitan ng `scan(directory, wildcard, hidden)`, na
sumasagot sa dalawang kalahati: ang mga file na tumutugma sa wildcard, ayon sa pangalan, at ang mga direktoryo na
nauuna ang `..`. Naghihintay ito sa disk, kaya basahin ito sa isang thread, gaya ng ginagawa ng `FileDialog` sa
pamamagitan ng [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `items` | `[]` | Ang mga `FileItem` na nakalista; punuin ito sa pamamagitan ng `show()`. |
| `search` | `""` | Ang na-type para hanapin sa listahan. |
| `framed`, `cursor`, `page_keys` | | Gaya ng sa [ListViewer](list-viewer.md). |

Ang `FileItem(name, is_dir, size=0, mtime=0.0)` ang hawak ng listahan at ipinapakita ng pane.

`FileInfoPane`:

| Property | Default | Ano ito |
|---|---|---|
| `path` | `""` | Ang unang linya: ang direktoryo at wildcard na nakalista. |
| `item` | `None` | Ang entry na inilalarawan sa ikalawang linya: pangalan, laki o *Direktoryo*, petsa. |
| `name_width` | `12` | Ang lapad ng column ng pangalan: ang pinakamahabang pangalang nakalista, hindi bababa sa labindalawa. |

Kung paano isinusulat ng pane ang petsa ay ang `FileInfoPane.stamp`, isang function ng mga segundo (`DD-MM-YY HH:MM`
maliban kung papalitan ito ng application sa class).

## Mga event at key

| Key | Ginagawa nito |
|---|---|
| Pagta-type | Lumilipat sa unang entry na ganoon ang simula, malaki man o maliit na titik; hindi pinapansin ang titik na walang nagsisimula rito |
| Backspace | Binabawi ang huling titik na hinanap |
| Up, Down, PgUp, PgDn, Home, End | Gumagalaw, gaya sa isang listahan, at sinisimulan muli ang paghahanap |
| Enter, pag-double-click | Ini-emit ang `ChosenEvent(item)` (`on_chosen`, o `on_<id>_chosen` sa parent) |

## Tingnan din

- [`FileList` sa sanggunian ng library](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
