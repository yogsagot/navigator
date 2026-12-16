<!-- source: cef12f25ee01 -->
# FileList

Einn af listum skráarglugga, skrárnar hans eða möppurnar: `TFileList` og `TDirectoryList` úr DOS Navigator. Hann er [ListViewer](list-viewer.md) með `FileItem`-færslum, þar sem nafn möppu endar á `/`, og innsláttur leitar í honum. Við hlið hans fer `FileInfoPane`, línurnar tvær undir listum skráarglugga sem segja hvar þeir eru og á hverju bendillinn stendur.

![Möppur og skrár í tveimur listum, upplýsingaspjaldið undir þeim lýsir „notes.md“](../../en/widgets/shots/file-list.svg)

## Í ívafi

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

Listarnir eru fylltir úr Python með `show(items)`, sem listar frá efsta atriði og byrjar leit upp á nýtt. Enter eða tvísmellur sendir `ChosenEvent` með atriðinu, sem nær til Python-helmingsins sem `on_files_chosen` og `on_dirs_chosen`. Spjaldið fylgir því sem forritið setur í `item` þess. [FileDialog](file-dialog.md) er þetta allt tengt saman.

## Í Python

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

Forrit les yfirleitt raunverulega möppu með `scan(directory, wildcard, hidden)`, sem svarar báðum helmingunum: skránum sem passa við algildistáknið, eftir nafni, og möppunum með `..` fremst. Það bíður eftir diskinum, svo að lestu það á þræði, eins og `FileDialog` gerir með [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `items` | `[]` | `FileItem`-færslurnar sem eru listaðar; fylltu með `show()`. |
| `search` | `""` | Það sem slegið hefur verið inn til að leita í listanum. |
| `framed`, `cursor`, `page_keys` | | Eins og í [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` er það sem listi geymir og spjaldið sýnir.

`FileInfoPane`:

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `path` | `""` | Fyrsta línan: mappan og algildistáknið sem listað er. |
| `item` | `None` | Færslan sem lýst er á annarri línu: nafn, stærð eða *Mappa*, dagsetning. |
| `name_width` | `12` | Breidd nafnadálksins: lengsta nafnið sem listað er, minnst tólf. |

Hvernig spjaldið ritar dagsetningu ræðst af `FileInfoPane.stamp`, falli af sekúndunum (`DD-MM-YY HH:MM` nema forritið skipti því út á klasanum).

## Atburðir og lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Innsláttur | Fara á fyrstu færsluna sem byrjar þannig, óháð há- og lágstöfum; staf sem ekkert byrjar á er hunsaður |
| Backspace | Taka aftur síðasta stafinn sem leitað var að |
| Up, Down, PgUp, PgDn, Home, End | Færa, eins og í lista, og byrja leitina upp á nýtt |
| Enter, tvísmellur | Senda `ChosenEvent(item)` (`on_chosen`, eða `on_<id>_chosen` á foreldrinu) |

## Sjá einnig

- [`FileList` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
