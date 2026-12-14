<!-- source: cef12f25ee01 -->
# FileList

Fayl muloqot oynasining roʻyxatlaridan biri, uning fayllari yoki jildlari: DOS Navigator ning `TFileList` va
`TDirectoryList` i. Bu `FileItem` yozuvlaridan iborat [ListViewer](list-viewer.md); jild nomi `/` bilan tugaydi, terish
esa roʻyxat boʻyicha qidiradi. Uning yonida `FileInfoPane` turadi -- fayl muloqot oynasi roʻyxatlari ostidagi, ular
qayerdaligini va kursor nima ustida turganini aytadigan ikki qator.

![Ikki roʻyxatdagi jildlar va fayllar, ularning ostidagi maʼlumot paneli "notes.md" ni tavsiflaydi](../../en/widgets/shots/file-list.svg)

## Belgilashda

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

Roʻyxatlar Python dan `show(items)` bilan toʻldiriladi: u roʻyxatni boshidan koʻrsatadi va qidiruvni qaytadan
boshlaydi. Enter yoki ikki marta bosish band bilan `ChosenEvent` chiqaradi, u Python yarmiga `on_files_chosen` va
`on_dirs_chosen` boʻlib yetib boradi. Panel dastur uning `item` iga nima qoʻysa, shunga ergashadi.
[FileDialog](file-dialog.md) -- bularning hammasi bir-biriga ulangan holda.

## Python da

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

Dastur odatda haqiqiy jildni `scan(directory, wildcard, hidden)` bilan oʻqiydi, u ikkala yarmini ham qaytaradi:
almashtiruvchi belgiga mos fayllarni nomi boʻyicha va boshida `..` turgan jildlarni. U diskni kutadi, shuning uchun
uni oqimda oʻqing, `FileDialog` [`Background`](../../../reference/navml/background.md#background) orqali qilganidek:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Roʻyxatdagi `FileItem` lar; uni `show()` bilan toʻldiring. |
| `search` | `""` | Roʻyxat boʻyicha qidirish uchun terilgan matn. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) dagidek. |

`FileItem(name, is_dir, size=0, mtime=0.0)` -- roʻyxat saqlaydigan va panel koʻrsatadigan narsa.

`FileInfoPane`:

| Xususiyat | Standart | Nima u |
|---|---|---|
| `path` | `""` | Birinchi qator: roʻyxatdagi jild va almashtiruvchi belgi. |
| `item` | `None` | Ikkinchi qatorda tavsiflanadigan yozuv: nom, oʻlcham yoki *Jild*, sana. |
| `name_width` | `12` | Nom ustunining kengligi: roʻyxatdagi eng uzun nom, kamida oʻn ikki. |

Panel sanani qanday yozishini `FileInfoPane.stamp` -- soniyalarning funksiyasi -- belgilaydi (ilova uni sinfda
almashtirmasa, `DD-MM-YY HH:MM`).

## Hodisalar va tugmalar

| Tugma | Nima qiladi |
|---|---|
| Terish | Shunday boshlanadigan birinchi yozuvga oʻtadi, harf katta-kichikligidan qatʼi nazar; hech narsa boshlanmaydigan harf eʼtiborga olinmaydi |
| Backspace | Qidirilgan oxirgi harfni qaytarib oladi |
| Up, Down, PgUp, PgDn, Home, End | Roʻyxatdagidek harakatlanadi va qidiruvni qaytadan boshlaydi |
| Enter, ikki marta bosish | `ChosenEvent(item)` chiqaradi (`on_chosen` yoki ota-vidjetda `on_<id>_chosen`) |

## Shuningdek qarang

- [`FileList` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
