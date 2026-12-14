<!-- source: cef12f25ee01 -->
# FileList

Vienas iš failų dialogo lango sąrašų, jo failai arba katalogai: DOS Navigator `TFileList` ir `TDirectoryList`. Tai
[ListViewer](list-viewer.md) iš `FileItem` įrašų, katalogo pavadinimas baigiasi `/`, o rašymas jame ieško. Šalia jo
dedamas `FileInfoPane` – dvi eilutės po failų dialogo lango sąrašais, nurodančios, kur jie yra ir ant ko stovi žymeklis.

![Katalogai ir failai dviejuose sąrašuose, po jais informacijos sritis, aprašanti „notes.md“](../../en/widgets/shots/file-list.svg)

## Žymėjime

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

Sąrašai užpildomi iš Python su `show(items)`, kuris rodo nuo viršaus ir paiešką pradeda iš naujo. Enter arba dvigubas
spustelėjimas siunčia `ChosenEvent` su įrašu, kuris Python pusę pasiekia kaip `on_files_chosen` ir `on_dirs_chosen`.
Sritis rodo tai, ką programa įdeda į jos `item`. [FileDialog](file-dialog.md) – visa tai, sujungta kartu.

## Python kalba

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

Programa paprastai skaito tikrą katalogą su `scan(directory, wildcard, hidden)`, kuris grąžina abi puses: šabloną
atitinkančius failus, surikiuotus pagal pavadinimą, ir katalogus, pirmiausia `..`. Jis laukia disko, todėl skaitykite
jį gijoje, kaip tai daro `FileDialog` per [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Išvardyti `FileItem`; užpildykite su `show()`. |
| `search` | `""` | Kas įvesta ieškant sąraše. |
| `framed`, `cursor`, `page_keys` | | Kaip [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` – tai, ką laiko sąrašas ir rodo sritis.

`FileInfoPane`:

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `path` | `""` | Pirmoji eilutė: rodomas katalogas ir šablonas. |
| `item` | `None` | Įrašas, aprašomas antrojoje eilutėje: pavadinimas, dydis arba *Katalogas*, data. |
| `name_width` | `12` | Pavadinimų stulpelio plotis: ilgiausias rodomas pavadinimas, bet ne mažiau kaip dvylika. |

Kaip sritis užrašo datą, nustato `FileInfoPane.stamp`, sekundžių funkcija (`DD-MM-YY HH:MM`, nebent programa ją
pakeičia klasėje).

## Įvykiai ir klavišai

| Klavišas | Ką jis daro |
|---|---|
| Rašymas | Pereina prie pirmojo įrašo, kuris taip prasideda, nepaisant raidžių dydžio; raidė, kuria niekas neprasideda, nepaisoma |
| Backspace | Atšaukia paskutinę ieškotą raidę |
| Up, Down, PgUp, PgDn, Home, End | Juda kaip sąraše ir paiešką pradeda iš naujo |
| Enter, dvigubas spustelėjimas | Siunčia `ChosenEvent(item)` (`on_chosen` arba tėvo `on_<id>_chosen`) |

## Taip pat žr.

- [`FileList` bibliotekos žinyne](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
