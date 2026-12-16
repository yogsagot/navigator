<!-- source: cef12f25ee01 -->
# FileList

Файл диалогунун тизмелеринин бири, анын файлдары же папкалары: DOS Navigator'дун `TFileList` жана `TDirectoryList` класстары. Бул `FileItem` жазууларынан турган [ListViewer](list-viewer.md), папканын аты `/` менен бүтөт, ал эми терүү анда издейт. Анын жанында `FileInfoPane` турат: файл диалогунун тизмелеринин астындагы, алар кайда экенин жана курсор эмненин үстүндө турганын айткан эки сап.

![Эки тизмедеги папкалар жана файлдар, алардын астындагы маалымат панели "notes.md" файлын сүрөттөйт](../../en/widgets/shots/file-list.svg)

## Белгилөөдө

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

Тизмелер Python'дон `show(items)` аркылуу толтурулат: ал тизмени башынан көрсөтөт жана издөөнү жаңыдан баштайт. Enter же кош чыкылдатуу элементи менен `ChosenEvent` жөнөтөт, ал Python жарымына `on_files_chosen` жана `on_dirs_chosen` болуп жетет. Панель программа анын `item` касиетине эмне койсо, ошону көрсөтөт. [FileDialog](file-dialog.md) -- мунун баары бирге туташтырылган түрү.

## Python'до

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

Программа адатта чыныгы папканы `scan(directory, wildcard, hidden)` аркылуу окуйт, ал эки жарымды тең кайтарат: алмаштыруучу белгиге дал келген файлдарды аты боюнча жана `..` биринчи турган папкаларды. Ал дискти күтөт, ошондуктан аны агымда окуңуз, `FileDialog` [`Background`](../../../reference/navml/background.md#background) аркылуу кылгандай:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Касиеттер

| Касиет | Демейки | Эмне |
|---|---|---|
| `items` | `[]` | Тизмеленген `FileItem` жазуулары; аны `show()` менен толтуруңуз. |
| `search` | `""` | Тизмеде издөө үчүн эмне терилгени. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) виджетиникиндей. |

`FileItem(name, is_dir, size=0, mtime=0.0)` -- тизме кармаган жана панель көрсөткөн нерсе.

`FileInfoPane`:

| Касиет | Демейки | Эмне |
|---|---|---|
| `path` | `""` | Биринчи сап: тизмеленген папка жана алмаштыруучу белги. |
| `item` | `None` | Экинчи сапта сүрөттөлгөн элемент: аты, өлчөмү же *Папка*, датасы. |
| `name_width` | `12` | Аттар мамычасынын кеңдиги: тизмедеги эң узун ат, жок дегенде он эки. |

Панелдин датаны кантип жазары -- `FileInfoPane.stamp`, секунддардын функциясы (тиркеме аны класста алмаштырбаса, `DD-MM-YY HH:MM`).

## Окуялар жана баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Терүү | Ушундай башталган биринчи элементке өтөт, регистрге карабай; эч нерсе башталбаган тамга этибарга алынбайт |
| Backspace | Изделген акыркы тамганы кайтарып алат |
| Up, Down, PgUp, PgDn, Home, End | Тизмедегидей жылат жана издөөнү жаңыдан баштайт |
| Enter, кош чыкылдатуу | `ChosenEvent(item)` жөнөтөт (`on_chosen` же ата-энеде `on_<id>_chosen`) |

## Ошондой эле караңыз

- [`FileList` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
