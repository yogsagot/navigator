<!-- source: cef12f25ee01 -->
# FileList

Яке аз рӯйхатҳои равзанаи гуфтугӯи файл, рӯйхати файлҳо ё ҷузвдонҳои он: `TFileList` ва `TDirectoryList`-и DOS
Navigator. Он [ListViewer](list-viewer.md)-и сабтҳои `FileItem` аст, номи ҷузвдон бо `/` тамом мешавад, ва чоп кардан
дар он ҷустуҷӯ мекунад. Дар паҳлӯи он `FileInfoPane` меистад: ду сатр дар зери рӯйхатҳои равзанаи гуфтугӯи файл, ки
мегӯянд онҳо дар куҷоянд ва курсор дар болои чист.

![Ҷузвдонҳо ва файлҳо дар ду рӯйхат, лавҳаи маълумот дар зери онҳо «notes.md»-ро тавсиф мекунад](../../en/widgets/shots/file-list.svg)

## Дар нишонагузорӣ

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

Рӯйхатҳо аз Python бо `show(items)` пур карда мешаванд, ки аз боло номбар мекунад ва ҷустуҷӯро аз нав оғоз мекунад.
Enter ё ду бор зер кардан `ChosenEvent`-ро бо унсур мефиристад, ки ба нимаи Python ҳамчун `on_files_chosen` ва
`on_dirs_chosen` мерасад. Лавҳа ба ҳар чизе, ки барнома ба `item`-и он мегузорад, пайравӣ мекунад.
[FileDialog](file-dialog.md) ҳамаи инҳост, ки ба ҳам пайваст шудаанд.

## Дар Python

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

Барнома одатан ҷузвдони воқеиро бо `scan(directory, wildcard, hidden)` мехонад, ки ҳар ду нимаро бармегардонад:
файлҳое, ки ба ниқоб (wildcard) мувофиқанд, аз рӯи ном, ва ҷузвдонҳо бо `..` дар аввал. Он дискро интизор мешавад, бинобар
ин онро дар ришта хонед, чунон ки `FileDialog` тавассути [`Background`](../../../reference/navml/background.md#background)
мекунад:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `items` | `[]` | `FileItem`-ҳои номбаршуда; онро бо `show()` пур кунед. |
| `search` | `""` | Он чи барои ҷустуҷӯ дар рӯйхат чоп шудааст. |
| `framed`, `cursor`, `page_keys` | | Мисли хосиятҳои [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` он чизест, ки рӯйхат нигоҳ медорад ва лавҳа нишон медиҳад.

`FileInfoPane`:

| Хосият | Пешфарз | Чист |
|---|---|---|
| `path` | `""` | Сатри аввал: ҷузвдон ва ниқоби номбаршуда. |
| `item` | `None` | Унсуре, ки дар сатри дуюм тавсиф мешавад: ном, андоза ё *Ҷузвдон*, сана. |
| `name_width` | `12` | Паҳнои сутуни ном: дарозтарин номи номбаршуда, на камтар аз дувоздаҳ. |

Лавҳа санаро чӣ гуна менависад, `FileInfoPane.stamp` муайян мекунад, ки функсияи сонияҳост (`DD-MM-YY HH:MM`, агар
барнома онро дар синф иваз накунад).

## Ҳодисаҳо ва тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Чоп кардан | Ба унсури аввале мегузарад, ки ҳамин тавр оғоз мешавад, бо ҳар гуна ҳарфҳои калон ё хурд; ҳарфе, ки ҳеҷ чиз бо он оғоз намешавад, нодида гирифта мешавад |
| Backspace | Ҳарфи охирини ҷустуҷӯшударо бозпас мегирад |
| Up, Down, PgUp, PgDn, Home, End | Мисли дар рӯйхат ҳаракат мекунад ва ҷустуҷӯро аз нав оғоз мекунад |
| Enter, ду бор зер кардан | `ChosenEvent(item)`-ро мефиристад (`on_chosen` ё `on_<id>_chosen` дар волид) |

## Инчунин нигаред

- [`FileList` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
