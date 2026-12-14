<!-- source: cef12f25ee01 -->
# FileList

Један од спискова дијалога датотека, његове датотеке или његове фасцикле: `TFileList` и `TDirectoryList` из
DOS Navigator-а. То је [ListViewer](list-viewer.md) записа `FileItem`, где се име фасцикле завршава знаком `/`, а
куцање претражује списак. Поред њега иде `FileInfoPane`, два реда испод спискова дијалога датотека која кажу где
се спискови налазе и на чему је курсор.

![Фасцикле и датотеке у два списка, а испод њих информативно окно које описује „notes.md“](../../en/widgets/shots/file-list.svg)

## У означавању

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

Спискови се пуне из Python-а помоћу `show(items)`, што их приказује од врха и претрагу почиње изнова. Enter или
двоклик емитује `ChosenEvent` са ставком, који стиже до Python половине као `on_files_chosen` и `on_dirs_chosen`.
Окно прати оно што програм стави у његов `item`. [FileDialog](file-dialog.md) је све ово, већ повезано.

## У Python-у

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

Програм обично чита стварну фасциклу помоћу `scan(directory, wildcard, hidden)`, што враћа обе половине: датотеке
које одговарају џокер знаку, по имену, и фасцикле са `..` на првом месту. Та функција чека на диск, па је читајте
у нити, као што то чини `FileDialog` преко [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `items` | `[]` | Наведени записи `FileItem`; попуњава се помоћу `show()`. |
| `search` | `""` | Оно што је откуцано да би се списак претражио. |
| `framed`, `cursor`, `page_keys` | | Као код [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` је оно што списак садржи и окно приказује.

`FileInfoPane`:

| Својство | Подразумевано | Шта је |
|---|---|---|
| `path` | `""` | Први ред: наведена фасцикла и џокер знак. |
| `item` | `None` | Ставка описана у другом реду: име, величина или *Фасцикла*, датум. |
| `name_width` | `12` | Ширина колоне имена: најдуже наведено име, најмање дванаест. |

Како окно записује датум одређује `FileInfoPane.stamp`, функција од секунди (`DD-MM-YY HH:MM`, осим ако је
апликација не замени на класи).

## Догађаји и тастери

| Тастер | Шта ради |
|---|---|
| Куцање | Прелази на прву ставку која тако почиње, без обзира на велика и мала слова; слово којим ништа не почиње се занемарује |
| Backspace | Враћа последње претражено слово |
| Up, Down, PgUp, PgDn, Home, End | Померају курсор, као у списку, и претрагу почињу изнова |
| Enter, двоклик | Емитује `ChosenEvent(item)` (`on_chosen`, или `on_<id>_chosen` на родитељу) |

## Видети такође

- [`FileList` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
