<!-- source: cef12f25ee01 -->
# FileList

Jeden zo zoznamov dialógového okna súborov, jeho súbory alebo adresáre: `TFileList` a `TDirectoryList` z DOS
Navigatora. Je to [ListViewer](list-viewer.md) záznamov `FileItem`, názov adresára končí na `/` a písaním sa v ňom
vyhľadáva. Vedľa neho patrí `FileInfoPane`, dva riadky pod zoznamami dialógového okna súborov, ktoré hovoria, kde sú
a na čom stojí kurzor.

![Adresáre a súbory v dvoch zoznamoch, pod nimi informačný panel s popisom „notes.md“](../../en/widgets/shots/file-list.svg)

## V značkovaní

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

Zoznamy sa plnia z Pythonu pomocou `show(items)`, ktoré vypisuje od začiatku a vyhľadávanie spustí odznova. Enter
alebo dvojité kliknutie vyšle `ChosenEvent` s položkou, ktorá sa k polovici v Pythone dostane ako `on_files_chosen`
a `on_dirs_chosen`. Panel sleduje to, čo program vloží do jeho `item`. [FileDialog](file-dialog.md) je toto všetko
prepojené dohromady.

## V Pythone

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

Program zvyčajne číta skutočný adresár pomocou `scan(directory, wildcard, hidden)`, ktoré vráti obe polovice:
súbory zodpovedajúce masce, podľa názvu, a adresáre s `..` na začiatku. Čaká na disk, takže ho čítajte vo vlákne,
ako to robí `FileDialog` cez [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `items` | `[]` | Vypísané záznamy `FileItem`; naplňte ich pomocou `show()`. |
| `search` | `""` | Čo bolo napísané na vyhľadávanie v zozname. |
| `framed`, `cursor`, `page_keys` | | Ako pri [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` je to, čo zoznam drží a panel zobrazuje.

`FileInfoPane`:

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `path` | `""` | Prvý riadok: vypísaný adresár a maska. |
| `item` | `None` | Položka opísaná na druhom riadku: názov, veľkosť alebo *Adresár*, dátum. |
| `name_width` | `12` | Šírka stĺpca názvu: najdlhší vypísaný názov, najmenej dvanásť. |

Ako panel zapisuje dátum, určuje `FileInfoPane.stamp`, funkcia sekúnd (`DD-MM-YY HH:MM`, ak ju aplikácia v triede
nenahradí).

## Udalosti a klávesy

| Kláves | Čo robí |
|---|---|
| Písanie | Presun na prvú položku, ktorá tak začína, bez ohľadu na veľkosť písmen; písmeno, ktorým nič nezačína, sa ignoruje |
| Backspace | Vezme späť posledné hľadané písmeno |
| Up, Down, PgUp, PgDn, Home, End | Presun ako v zozname a vyhľadávanie odznova |
| Enter, dvojité kliknutie | Vyšle `ChosenEvent(item)` (`on_chosen` alebo `on_<id>_chosen` na rodičovi) |

## Pozri tiež

- [`FileList` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
