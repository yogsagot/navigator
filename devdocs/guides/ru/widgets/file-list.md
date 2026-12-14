<!-- source: cef12f25ee01 -->
# FileList

Один из списков файлового диалога, его файлы или его каталоги: `TFileList` и `TDirectoryList` из DOS Navigator. Это
[ListViewer](list-viewer.md) из записей `FileItem`, имя каталога заканчивается на `/`, а ввод текста ищет по нему.
Рядом с ним ставится `FileInfoPane` -- две строки под списками файлового диалога, которые говорят, где они находятся
и на чём стоит курсор.

![Каталоги и файлы в двух списках, под ними информационная панель описывает «notes.md»](../../en/widgets/shots/file-list.svg)

## В разметке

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

Списки заполняются из Python методом `show(items)`, который показывает список с начала и начинает поиск заново.
Enter или двойной щелчок отправляет `ChosenEvent` с элементом, который доходит до половины на Python как
`on_files_chosen` и `on_dirs_chosen`. Панель следует за тем, что программа кладёт в её `item`.
[FileDialog](file-dialog.md) -- это всё это, уже связанное воедино.

## На Python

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

Обычно программа читает настоящий каталог через `scan(directory, wildcard, hidden)`, который возвращает обе половины:
файлы, подходящие под шаблон, по имени, и каталоги с `..` в начале. Он ждёт диска, поэтому читайте его в потоке, как
это делает `FileDialog` через [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `items` | `[]` | Показанные `FileItem`; заполняйте через `show()`. |
| `search` | `""` | Что введено для поиска по списку. |
| `framed`, `cursor`, `page_keys` | | Как у [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` -- то, что хранит список и показывает панель.

`FileInfoPane`:

| Свойство | По умолчанию | Что это |
|---|---|---|
| `path` | `""` | Первая строка: показанные каталог и шаблон. |
| `item` | `None` | Элемент, описанный во второй строке: имя, размер или *Каталог*, дата. |
| `name_width` | `12` | Ширина столбца имени: самое длинное показанное имя, но не меньше двенадцати. |

Как панель записывает дату, определяет `FileInfoPane.stamp`, функция от секунд (`DD-MM-YY HH:MM`, если приложение не
заменит её в классе).

## События и клавиши

| Клавиша | Что делает |
|---|---|
| Ввод текста | Переход к первому элементу, который так начинается, без учёта регистра; буква, с которой ничего не начинается, игнорируется |
| Backspace | Отменяет последнюю введённую для поиска букву |
| Up, Down, PgUp, PgDn, Home, End | Перемещение, как в списке, и поиск начинается заново |
| Enter, двойной щелчок | Отправляет `ChosenEvent(item)` (`on_chosen` или `on_<id>_chosen` у родителя) |

## См. также

- [`FileList` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
