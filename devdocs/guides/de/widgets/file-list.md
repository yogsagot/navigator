<!-- source: cef12f25ee01 -->
# FileList

Eine der Listen eines Dateidialogs, seine Dateien oder seine Verzeichnisse: `TFileList` und `TDirectoryList` von DOS
Navigator. Sie ist ein [ListViewer](list-viewer.md) aus `FileItem`-Datensätzen, der Name eines Verzeichnisses endet
auf `/`, und Tippen durchsucht sie. Daneben steht `FileInfoPane`, die zwei Zeilen unter den Listen eines
Dateidialogs, die sagen, wo sie sind und worauf der Cursor steht.

![Verzeichnisse und Dateien in zwei Listen, darunter der Infobereich, der "notes.md" beschreibt](../../en/widgets/shots/file-list.svg)

## In Markup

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

Die Listen werden aus Python mit `show(items)` gefüllt, das von oben auflistet und eine Suche neu beginnt. Enter oder
ein Doppelklick sendet `ChosenEvent` mit dem Eintrag, das die Python-Hälfte als `on_files_chosen` und
`on_dirs_chosen` erreicht. Der Bereich folgt dem, was das Programm in sein `item` legt. [FileDialog](file-dialog.md)
ist all das fertig verdrahtet.

## In Python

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

Ein Programm liest ein echtes Verzeichnis meist mit `scan(directory, wildcard, hidden)`, das beide Hälften liefert:
die Dateien, die zum Platzhalter passen, nach Namen, und die Verzeichnisse mit `..` zuerst. Es wartet auf die
Festplatte, also lesen Sie es in einem Thread, wie es `FileDialog` über
[`Background`](../../../reference/navml/background.md#background) tut:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Die aufgelisteten `FileItem`s; füllen Sie sie mit `show()`. |
| `search` | `""` | Was zum Durchsuchen der Liste getippt wurde. |
| `framed`, `cursor`, `page_keys` | | Wie beim [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` ist, was eine Liste enthält und der Bereich zeigt.

`FileInfoPane`:

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `path` | `""` | Die erste Zeile: das aufgelistete Verzeichnis und der Platzhalter. |
| `item` | `None` | Der Eintrag, den die zweite Zeile beschreibt: Name, Größe oder *Verzeichnis*, Datum. |
| `name_width` | `12` | Die Breite der Namensspalte: der längste aufgelistete Name, mindestens zwölf. |

Wie der Bereich ein Datum schreibt, bestimmt `FileInfoPane.stamp`, eine Funktion der Sekunden (`DD-MM-YY HH:MM`,
sofern die Anwendung sie nicht an der Klasse ersetzt).

## Ereignisse und Tasten

| Taste | Wirkung |
|---|---|
| Tippen | Springt zum ersten Eintrag, der so beginnt, in beliebiger Groß-/Kleinschreibung; ein Buchstabe, mit dem nichts beginnt, wird ignoriert |
| Backspace | Nimmt den zuletzt gesuchten Buchstaben zurück |
| Up, Down, PgUp, PgDn, Home, End | Bewegen wie in einer Liste und beginnen die Suche neu |
| Enter, ein Doppelklick | Sendet `ChosenEvent(item)` (`on_chosen` oder `on_<id>_chosen` am Elternteil) |

## Siehe auch

- [`FileList` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
