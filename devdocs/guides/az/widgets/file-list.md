<!-- source: cef12f25ee01 -->
# FileList

Fayl dialoqunun siyahılarından biri, onun faylları və ya qovluqları: DOS Navigator-un `TFileList` və `TDirectoryList`-i.
Bu, `FileItem` yazılarından ibarət [ListViewer](list-viewer.md)-dır, qovluğun adı `/` ilə bitir və yazmaq onda
axtarış edir. Onun yanında `FileInfoPane` durur: fayl dialoqunun siyahılarının altında onların harada olduğunu və
kursorun nəyin üzərində olduğunu deyən iki sətir.

![İki siyahıda qovluqlar və fayllar, onların altında "notes.md"-ni təsvir edən məlumat paneli](../../en/widgets/shots/file-list.svg)

## Nişanlamada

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

Siyahılar Python-dan `show(items)` ilə doldurulur; o, siyahını yuxarıdan göstərir və axtarışı yenidən başladır. Enter
və ya cüt klik bəndlə birlikdə `ChosenEvent` göndərir, bu da Python yarısına `on_files_chosen` və `on_dirs_chosen`
kimi çatır. Panel proqramın onun `item`-inə qoyduğunu izləyir. [FileDialog](file-dialog.md) bütün bunların bir-birinə
bağlanmış halıdır.

## Python-da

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

Proqram adətən həqiqi qovluğu `scan(directory, wildcard, hidden)` ilə oxuyur; o, hər iki yarını qaytarır: maskaya
uyğun gələn faylları ada görə, qovluqları isə `..` birinci olmaqla. O, diski gözləyir, ona görə də onu axında (thread)
oxuyun, `FileDialog`-un [`Background`](../../../reference/navml/background.md#background) vasitəsilə etdiyi kimi:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Sadalanan `FileItem`-lər; onu `show()` ilə doldurun. |
| `search` | `""` | Siyahıda axtarmaq üçün yazılmış mətn. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)-dakı kimi. |

`FileItem(name, is_dir, size=0, mtime=0.0)` siyahının saxladığı və panelin göstərdiyi şeydir.

`FileInfoPane`:

| Xassə | Standart | Nədir |
|---|---|---|
| `path` | `""` | Birinci sətir: sadalanan qovluq və maska. |
| `item` | `None` | İkinci sətirdə təsvir olunan element: ad, ölçü və ya *Qovluq*, tarix. |
| `name_width` | `12` | Ad sütununun eni: sadalanan ən uzun ad, ən azı on iki. |

Panelin tarixi necə yazdığı `FileInfoPane.stamp`-dır, saniyələrin funksiyası (tətbiq onu sinifdə əvəz etmirsə,
`DD-MM-YY HH:MM`).

## Hadisələr və düymələr

| Düymə | Nə edir |
|---|---|
| Yazmaq | Böyük-kiçik hərfdən asılı olmayaraq belə başlayan ilk elementə keçir; heç bir elementin başlamadığı hərf nəzərə alınmır |
| Backspace | Axtarılan sonuncu hərfi geri götürür |
| Up, Down, PgUp, PgDn, Home, End | Siyahıdakı kimi hərəkət edir və axtarışı yenidən başladır |
| Enter, cüt klik | `ChosenEvent(item)` göndərir (`on_chosen` və ya valideyndə `on_<id>_chosen`) |

## Həmçinin baxın

- [`FileList` kitabxana arayışında](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
