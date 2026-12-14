<!-- source: cef12f25ee01 -->
# FileList

Один зі списків файлового діалогу -- його файли або його каталоги: `TFileList` і `TDirectoryList` із DOS Navigator.
Це [ListViewer](list-viewer.md) із записів `FileItem`, де назва каталогу закінчується на `/`, і введення тексту шукає
в ньому. Поруч стоїть `FileInfoPane` -- два рядки під списками файлового діалогу, які кажуть, де вони і на чому стоїть
курсор.

![Каталоги й файли у двох списках, під ними інформаційна панель, що описує «notes.md»](../../en/widgets/shots/file-list.svg)

## У розмітці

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

Списки заповнюються з Python через `show(items)`, що показує список з початку й починає пошук заново. Enter або
подвійне клацання надсилає `ChosenEvent` з елементом, який доходить до половини на Python як `on_files_chosen` і
`on_dirs_chosen`. Панель стежить за тим, що програма кладе в її `item`. [FileDialog](file-dialog.md) -- це все це,
уже з'єднане між собою.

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

Зазвичай програма читає справжній каталог через `scan(directory, wildcard, hidden)`, що повертає обидві половини:
файли, які відповідають шаблону, за назвою, і каталоги з `..` першим. Ця функція чекає на диск, тож викликайте її в
потоці, як це робить `FileDialog` через [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `items` | `[]` | Показані `FileItem`; заповнюйте через `show()`. |
| `search` | `""` | Що введено для пошуку в списку. |
| `framed`, `cursor`, `page_keys` | | Як у [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` -- це те, що містить список і показує панель.

`FileInfoPane`:

| Властивість | Типово | Що це |
|---|---|---|
| `path` | `""` | Перший рядок: показаний каталог і шаблон. |
| `item` | `None` | Запис, описаний у другому рядку: назва, розмір або *Каталог*, дата. |
| `name_width` | `12` | Ширина стовпця назв: найдовша показана назва, щонайменше дванадцять. |

Як панель записує дату, визначає `FileInfoPane.stamp`, функція від секунд (`DD-MM-YY HH:MM`, якщо застосунок не
замінить її в класі).

## Події та клавіші

| Клавіша | Що робить |
|---|---|
| Введення тексту | Переходить до першого запису, що так починається, без огляду на регістр; літера, з якої нічого не починається, ігнорується |
| Backspace | Скасовує останню введену для пошуку літеру |
| Up, Down, PgUp, PgDn, Home, End | Переміщують, як у списку, і починають пошук заново |
| Enter, подвійне клацання | Надсилають `ChosenEvent(item)` (`on_chosen` або `on_<id>_chosen` у батьківському віджеті) |

## Див. також

- [`FileList` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
