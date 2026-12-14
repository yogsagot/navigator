<!-- source: cef12f25ee01 -->
# FileList

Един от списъците на диалоговия прозорец за файлове, с файловете или с папките му: `TFileList` и `TDirectoryList` на
DOS Navigator. Това е [ListViewer](list-viewer.md) от записи `FileItem`, като името на папка завършва на `/`, а
въвеждането на текст търси в него. До него стои `FileInfoPane`, двата реда под списъците на диалоговия прозорец за
файлове, които казват къде са те и на какво е курсорът.

![Папки и файлове в два списъка, а панелът с информация под тях описва „notes.md“](../../en/widgets/shots/file-list.svg)

## В маркирането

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

Списъците се попълват от Python с `show(items)`, който изброява отгоре и започва търсенето отначало. Enter или двойно
щракване изпраща `ChosenEvent` с елемента, който стига до половината на Python като `on_files_chosen` и
`on_dirs_chosen`. Панелът следва каквото програмата сложи в неговия `item`. [FileDialog](file-dialog.md) е всичко
това, вече свързано.

## В Python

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

Обикновено програмата чете истинска папка със `scan(directory, wildcard, hidden)`, който отговаря с двете половини:
файловете, отговарящи на маската, по име, и папките с `..` най-напред. Той чака диска, затова го четете в нишка, както
прави `FileDialog` чрез [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `items` | `[]` | Изброените `FileItem`; попълнете го с `show()`. |
| `search` | `""` | Какво е въведено за търсене в списъка. |
| `framed`, `cursor`, `page_keys` | | Като тези на [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` е това, което съдържа списъкът и показва панелът.

`FileInfoPane`:

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `path` | `""` | Първият ред: изброените папка и маска. |
| `item` | `None` | Записът, описан на втория ред: име, размер или *Папка*, дата. |
| `name_width` | `12` | Ширината на колоната с имена: най-дългото изброено име, най-малко дванадесет. |

Как панелът изписва дата определя `FileInfoPane.stamp`, функция от секундите (`DD-MM-YY HH:MM`, освен ако
приложението не я замени в класа).

## Събития и клавиши

| Клавиш | Какво прави |
|---|---|
| Въвеждане на текст | Отива на първия запис, който започва така, без значение главни или малки букви; буква, с която нищо не започва, се пренебрегва |
| Backspace | Връща последната търсена буква |
| Up, Down, PgUp, PgDn, Home, End | Придвижват, както в списък, и започват търсенето отначало |
| Enter, двойно щракване | Изпраща `ChosenEvent(item)` (`on_chosen` или `on_<id>_chosen` в родителя) |

## Вижте също

- [`FileList` в справочника на библиотеката](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
