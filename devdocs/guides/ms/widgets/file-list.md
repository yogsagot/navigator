<!-- source: cef12f25ee01 -->
# FileList

Salah satu senarai kotak dialog fail, sama ada failnya atau direktorinya: `TFileList` dan `TDirectoryList` DOS
Navigator. Ia ialah [ListViewer](list-viewer.md) bagi rekod `FileItem`, dengan nama direktori berakhir dengan `/`, dan
menaip akan mencarinya. Di sebelahnya terletak `FileInfoPane`, dua baris di bawah senarai-senarai kotak dialog fail yang
menyatakan di mana ia berada dan apa yang berada di bawah kursor.

![Direktori dan fail dalam dua senarai, dengan anak tetingkap maklumat di bawahnya menerangkan "notes.md"](../../en/widgets/shots/file-list.svg)

## Dalam penanda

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

Senarai-senarai itu diisi dari Python dengan `show(items)`, yang menyenaraikan dari atas dan memulakan carian semula.
Enter atau klik dua kali memancarkan `ChosenEvent` bersama item itu, yang sampai ke separuh Python sebagai
`on_files_chosen` dan `on_dirs_chosen`. Anak tetingkap itu mengikut apa sahaja yang diletakkan oleh program dalam
`item` miliknya. [FileDialog](file-dialog.md) ialah semua ini yang sudah disambungkan.

## Dalam Python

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

Program biasanya membaca direktori sebenar dengan `scan(directory, wildcard, hidden)`, yang menjawab kedua-dua
separuh: fail-fail yang sepadan dengan kad bebas, mengikut nama, dan direktori-direktori dengan `..` di hadapan. Ia
menunggu cakera, jadi bacanya pada thread, seperti yang dilakukan oleh `FileDialog` melalui
[`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | `FileItem` yang disenaraikan; isikannya dengan `show()`. |
| `search` | `""` | Apa yang telah ditaip untuk mencari dalam senarai itu. |
| `framed`, `cursor`, `page_keys` | | Seperti pada [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` ialah apa yang dipegang oleh senarai dan dipaparkan oleh anak tetingkap.

`FileInfoPane`:

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `path` | `""` | Baris pertama: direktori dan kad bebas yang disenaraikan. |
| `item` | `None` | Entri yang diterangkan pada baris kedua: nama, saiz atau *Direktori*, tarikh. |
| `name_width` | `12` | Lebar lajur nama: nama terpanjang yang disenaraikan, sekurang-kurangnya dua belas. |

Cara anak tetingkap itu menulis tarikh ialah `FileInfoPane.stamp`, sebuah fungsi bagi saat (`DD-MM-YY HH:MM`
melainkan aplikasi menggantikannya pada kelas).

## Peristiwa dan kekunci

| Kekunci | Fungsinya |
|---|---|
| Menaip | Beralih ke entri pertama yang bermula sedemikian, tanpa mengira huruf besar atau kecil; huruf yang tidak memulakan apa-apa diabaikan |
| Backspace | Menarik balik huruf terakhir yang dicari |
| Up, Down, PgUp, PgDn, Home, End | Bergerak, seperti dalam senarai, dan memulakan carian semula |
| Enter, klik dua kali | Memancarkan `ChosenEvent(item)` (`on_chosen`, atau `on_<id>_chosen` pada induk) |

## Lihat juga

- [`FileList` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
