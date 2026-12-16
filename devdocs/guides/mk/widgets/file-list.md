<!-- source: cef12f25ee01 -->
# FileList

Една од листите на дијалогот за датотеки, неговите датотеки или неговите папки: `TFileList` и `TDirectoryList` од DOS Navigator. Тоа е [ListViewer](list-viewer.md) од записи `FileItem`, каде името на папката завршува на `/`, а со пишување се пребарува. До него оди `FileInfoPane`, двата реда под листите на дијалогот за датотеки што кажуваат каде се тие и на што е курсорот.

![Папки и датотеки во две листи, со информативниот панел под нив што ја опишува „notes.md“](../../en/widgets/shots/file-list.svg)

## Во јазикот за означување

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

Листите се пополнуваат од Python со `show(items)`, што наведува од врвот и го почнува пребарувањето одново. Enter или двоен клик емитува `ChosenEvent` со ставката, која стига до половината на Python како `on_files_chosen` и `on_dirs_chosen`. Панелот го следи она што програмата ќе го стави во неговиот `item`. [FileDialog](file-dialog.md) е сето ова поврзано заедно.

## Во Python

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

Програмата обично чита вистинска папка со `scan(directory, wildcard, hidden)`, што ги дава двете половини: датотеките што одговараат на маската, по име, и папките со `..` на прво место. Тоа чека на дискот, па читајте го во нишка, како што прави `FileDialog` преку [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `items` | `[]` | Наведените `FileItem`; пополнете ги со `show()`. |
| `search` | `""` | Што е внесено за пребарување на листата. |
| `framed`, `cursor`, `page_keys` | | Како кај [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` е она што го содржи листата и го прикажува панелот.

`FileInfoPane`:

| Својство | Основно | Што е |
|---|---|---|
| `path` | `""` | Првиот ред: наведената папка и маска. |
| `item` | `None` | Ставката опишана во вториот ред: име, големина или *Папка*, датум. |
| `name_width` | `12` | Ширината на колоната за име: најдолгото наведено име, најмалку дванаесет. |

Начинот на кој панелот пишува датум е `FileInfoPane.stamp`, функција од секундите (`DD-MM-YY HH:MM`, освен ако апликацијата не ја замени на класата).

## Настани и тастери

| Тастер | Што прави |
|---|---|
| Пишување | Оди на првата ставка што почнува така, без разлика на големината на буквите; буква со која ништо не почнува се занемарува |
| Backspace | Ја враќа последната пребарана буква |
| Up, Down, PgUp, PgDn, Home, End | Поместување, како во листа, и пребарувањето почнува одново |
| Enter, двоен клик | Емитува `ChosenEvent(item)` (`on_chosen`, или `on_<id>_chosen` на родителот) |

## Видете исто така

- [`FileList` во референцата за библиотеката](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
