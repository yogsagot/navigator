<!-- source: cef12f25ee01 -->
# FileList

Jedna z list okna dialogowego plików, jego pliki albo jego katalogi: `TFileList` i `TDirectoryList` z DOS
Navigatora. To [ListViewer](list-viewer.md) z rekordami `FileItem`, gdzie nazwa katalogu kończy się na `/`, a
pisanie przeszukuje listę. Obok stoi `FileInfoPane`, dwa wiersze pod listami okna dialogowego plików, które mówią,
gdzie one są i na czym stoi kursor.

![Katalogi i pliki w dwóch listach, pod nimi panel informacji opisujący „notes.md”](../../en/widgets/shots/file-list.svg)

## W znacznikach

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

Listy wypełnia się z Pythona przez `show(items)`, które pokazuje listę od góry i zaczyna wyszukiwanie od nowa. Enter
lub dwuklik emituje `ChosenEvent` z pozycją, które dociera do połowy w Pythonie jako `on_files_chosen` i
`on_dirs_chosen`. Panel informacji podąża za tym, co program włoży do jego `item`. [FileDialog](file-dialog.md) to
wszystko to połączone razem.

## W Pythonie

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

Program zwykle czyta prawdziwy katalog przez `scan(directory, wildcard, hidden)`, które zwraca obie połowy: pliki
pasujące do wzorca, według nazwy, i katalogi z `..` na początku. Czeka ono na dysk, więc trzeba je czytać w wątku,
tak jak `FileDialog` robi to przez [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Wyświetlane elementy `FileItem`; wypełnia się je przez `show()`. |
| `search` | `""` | Co zostało wpisane, by przeszukać listę. |
| `framed`, `cursor`, `page_keys` | | Jak w [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` to to, co trzyma lista i pokazuje panel informacji.

`FileInfoPane`:

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `path` | `""` | Pierwszy wiersz: wyświetlany katalog i wzorzec. |
| `item` | `None` | Pozycja opisana w drugim wierszu: nazwa, rozmiar lub *Katalog*, data. |
| `name_width` | `12` | Szerokość kolumny nazw: najdłuższa wyświetlana nazwa, co najmniej dwanaście. |

Jak panel zapisuje datę, decyduje `FileInfoPane.stamp`, funkcja sekund (`DD-MM-YY HH:MM`, chyba że aplikacja
podmieni ją w klasie).

## Zdarzenia i klawisze

| Klawisz | Co robi |
|---|---|
| Pisanie | Przejście do pierwszej pozycji, która tak się zaczyna, bez względu na wielkość liter; litera, od której nic się nie zaczyna, jest pomijana |
| Backspace | Cofa ostatnią wyszukiwaną literę |
| Up, Down, PgUp, PgDn, Home, End | Ruch jak w liście; wyszukiwanie zaczyna się od nowa |
| Enter, dwuklik | Emituje `ChosenEvent(item)` (`on_chosen` lub `on_<id>_chosen` w rodzicu) |

## Zobacz też

- [`FileList` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
