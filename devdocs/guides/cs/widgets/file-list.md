<!-- source: cef12f25ee01 -->
# FileList

Jeden ze seznamů dialogového okna souborů, jeho soubory nebo adresáře: `TFileList` a `TDirectoryList` z DOS
Navigatoru. Je to [ListViewer](list-viewer.md) záznamů `FileItem`, název adresáře končí na `/` a psaní v něm
vyhledává. Vedle něj patří `FileInfoPane`, dva řádky pod seznamy dialogového okna souborů, které říkají, kde jsou a na
čem stojí kurzor.

![Adresáře a soubory ve dvou seznamech, informační panel pod nimi popisuje „notes.md“](../../en/widgets/shots/file-list.svg)

## Ve značkování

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

Seznamy se plní z Pythonu metodou `show(items)`, která vypisuje od začátku a vyhledávání začne znovu. Enter nebo
dvojklik vyšle `ChosenEvent` s položkou, která dorazí do pythonové poloviny jako `on_files_chosen` a
`on_dirs_chosen`. Panel sleduje cokoli, co program vloží do jeho `item`. [FileDialog](file-dialog.md) je tohle vše
propojené dohromady.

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

Program obvykle čte skutečný adresář funkcí `scan(directory, wildcard, hidden)`, která vrátí obě poloviny: soubory
odpovídající masce, podle jména, a adresáře s `..` na začátku. Čeká na disk, proto ji volejte ve vlákně, jako to dělá
`FileDialog` přes [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `items` | `[]` | Vypsané `FileItem`; naplňte je metodou `show()`. |
| `search` | `""` | Co bylo napsáno k vyhledávání v seznamu. |
| `framed`, `cursor`, `page_keys` | | Jako u [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` je to, co seznam drží a panel zobrazuje.

`FileInfoPane`:

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `path` | `""` | První řádek: vypsaný adresář a maska. |
| `item` | `None` | Položka popsaná na druhém řádku: jméno, velikost nebo *Adresář*, datum. |
| `name_width` | `12` | Šířka sloupce jmen: nejdelší vypsané jméno, nejméně dvanáct. |

Jak panel zapisuje datum, určuje `FileInfoPane.stamp`, funkce sekund (`DD-MM-YY HH:MM`, pokud ji aplikace na třídě
nenahradí).

## Události a klávesy

| Klávesa | Co dělá |
|---|---|
| Psaní | Přesun na první položku, která tak začíná, bez ohledu na velikost písmen; písmeno, kterým nic nezačíná, se ignoruje |
| Backspace | Vezme zpět poslední hledané písmeno |
| Up, Down, PgUp, PgDn, Home, End | Pohyb jako v seznamu; vyhledávání začne znovu |
| Enter, dvojklik | Vyšle `ChosenEvent(item)` (`on_chosen`, nebo `on_<id>_chosen` na rodiči) |

## Viz také

- [`FileList` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
