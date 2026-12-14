<!-- source: cef12f25ee01 -->
# FileList

Üks failidialoogi loenditest, selle failid või kataloogid: DOS Navigatori `TFileList` ja `TDirectoryList`. See on
`FileItem`-kirjete [ListViewer](list-viewer.md), kataloogi nimi lõpeb märgiga `/` ning tippimine otsib selles. Selle
kõrvale käib `FileInfoPane`, kaks rida failidialoogi loendite all, mis ütlevad, kus need on ja millel kursor on.

![Kataloogid ja failid kahes loendis, nende all infopaan, mis kirjeldab faili „notes.md“](../../en/widgets/shots/file-list.svg)

## Märgistuses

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

Loendid täidetakse Pythonist meetodiga `show(items)`, mis loetleb algusest ja alustab otsingut uuesti. Enter või
topeltklõps saadab sündmuse `ChosenEvent` koos kirjega ja see jõuab Pythoni poolde kui `on_files_chosen` ja
`on_dirs_chosen`. Paan järgib seda, mida programm selle `item`-isse paneb. [FileDialog](file-dialog.md) on see kõik
kokku ühendatuna.

## Pythonis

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

Tavaliselt loeb programm päris kataloogi funktsiooniga `scan(directory, wildcard, hidden)`, mis vastab mõlema poolega:
metamärgimustrile vastavad failid nime järgi ja kataloogid, `..` esimesena. See ootab ketta järel, nii et lugege seda
lõimes, nagu `FileDialog` teeb klassi [`Background`](../../../reference/navml/background.md#background) kaudu:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `items` | `[]` | Loetletud `FileItem`-id; täitke see meetodiga `show()`. |
| `search` | `""` | Mida loendist otsimiseks on tipitud. |
| `framed`, `cursor`, `page_keys` | | Nagu vidinal [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` on see, mida loend hoiab ja paan näitab.

`FileInfoPane`:

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `path` | `""` | Esimene rida: loetletud kataloog ja metamärgimuster. |
| `item` | `None` | Teisel real kirjeldatud kirje: nimi, suurus või *Kataloog*, kuupäev. |
| `name_width` | `12` | Nimeveeru laius: pikim loetletud nimi, vähemalt kaksteist. |

Kuidas paan kuupäeva kirjutab, on `FileInfoPane.stamp`, sekundite funktsioon (`DD-MM-YY HH:MM`, kui rakendus seda
klassis ei asenda).

## Sündmused ja klahvid

| Klahv | Mida see teeb |
|---|---|
| Tippimine | Liigub esimesele kirjele, mis nii algab, suur- ja väiketähti eristamata; tähte, millega midagi ei alga, eiratakse |
| Backspace | Võtab viimase otsitud tähe tagasi |
| Up, Down, PgUp, PgDn, Home, End | Liigub nagu loendis ja alustab otsingut uuesti |
| Enter, topeltklõps | Saadab sündmuse `ChosenEvent(item)` (`on_chosen` või vanemal `on_<id>_chosen`) |

## Vaata ka

- [`FileList` teegi teatmikus](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
