<!-- source: cef12f25ee01 -->
# FileList

Адзін са спісаў файлавага дыялогу, файлаў або тэчак: `TFileList` і `TDirectoryList` з DOS Navigator. Гэта
[ListViewer](list-viewer.md) з запісаў `FileItem`, імя тэчкі заканчваецца на `/`, а ўвод тэксту шукае ў ім. Побач
з ім ідзе `FileInfoPane` — два радкі пад спісамі файлавага дыялогу, якія кажуць, дзе яны і на чым стаіць курсор.

![Тэчкі і файлы ў двух спісах, пад імі панэль звестак апісвае «notes.md»](../../en/widgets/shots/file-list.svg)

## У разметцы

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

Спісы запаўняюцца з Python праз `show(items)`, які паказвае спіс зверху і пачынае пошук нанова. Enter або падвойная
пстрычка адпраўляе `ChosenEvent` з элементам, які даходзіць да паловы на Python як `on_files_chosen` і
`on_dirs_chosen`. Панэль адлюстроўвае тое, што праграма кладзе ў яе `item`. [FileDialog](file-dialog.md) — гэта
ўсё гэта, ужо злучанае разам.

## У Python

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

Звычайна праграма чытае сапраўдную тэчку праз `scan(directory, wildcard, hidden)`, які вяртае абедзве паловы: файлы,
што адпавядаюць шаблону, па імені, і тэчкі з `..` першай. Ён чакае дыск, таму чытайце яго ў патоку, як робіць
`FileDialog` праз [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `items` | `[]` | `FileItem`, якія паказвае спіс; запаўняйце праз `show()`. |
| `search` | `""` | Што набрана для пошуку ў спісе. |
| `framed`, `cursor`, `page_keys` | | Як у [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` — тое, што трымае спіс і паказвае панэль.

`FileInfoPane`:

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `path` | `""` | Першы радок: тэчка і шаблон, якія паказаныя. |
| `item` | `None` | Запіс, апісаны ў другім радку: імя, памер або *Тэчка*, дата. |
| `name_width` | `12` | Шырыня слупка імёнаў: самае доўгае паказанае імя, не менш за дванаццаць. |

Як панэль запісвае дату, вызначае `FileInfoPane.stamp`, функцыя ад секунд (`DD-MM-YY HH:MM`, калі праграма не
заменіць яе ў класе).

## Падзеі і клавішы

| Клавіша | Што яна робіць |
|---|---|
| Увод тэксту | Пераходзіць да першага запісу, які так пачынаецца, без уліку рэгістра; літара, з якой нічога не пачынаецца, ігнаруецца |
| Backspace | Адмяняе апошнюю літару пошуку |
| Up, Down, PgUp, PgDn, Home, End | Перамяшчаюць, як у спісе, і пачынаюць пошук нанова |
| Enter, падвойная пстрычка | Адпраўляюць `ChosenEvent(item)` (`on_chosen`, або `on_<id>_chosen` у бацькоўскага віджэта) |

## Глядзіце таксама

- [`FileList` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
