<!-- source: cef12f25ee01 -->
# FileList

Salah satu daftar kotak dialog berkas, daftar berkasnya atau daftar direktorinya: `TFileList` dan `TDirectoryList`
dari DOS Navigator. Ini adalah [ListViewer](list-viewer.md) berisi record `FileItem`, nama direktori diakhiri `/`,
dan mengetik akan mencari di dalamnya. Di sampingnya ada `FileInfoPane`, dua baris di bawah daftar-daftar kotak
dialog berkas yang menyatakan di mana daftar itu berada dan apa yang berada di bawah kursor.

![Direktori dan berkas dalam dua daftar, panel info di bawahnya menjelaskan "notes.md"](../../en/widgets/shots/file-list.svg)

## Dalam markup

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

Daftar-daftar itu diisi dari Python dengan `show(items)`, yang mendaftar dari atas dan memulai pencarian dari awal.
Enter atau klik ganda memancarkan `ChosenEvent` dengan item itu, yang sampai ke bagian Python sebagai
`on_files_chosen` dan `on_dirs_chosen`. Panel info mengikuti apa pun yang dimasukkan program ke `item`-nya.
[FileDialog](file-dialog.md) adalah semua ini yang sudah dirangkai.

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

Biasanya program membaca direktori sungguhan dengan `scan(directory, wildcard, hidden)`, yang menjawab kedua bagian:
berkas-berkas yang cocok dengan wildcard, menurut nama, dan direktori-direktori dengan `..` lebih dulu. Fungsi ini
menunggu disk, jadi bacalah di sebuah thread, seperti yang dilakukan `FileDialog` melalui
[`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | `FileItem` yang didaftar; isilah dengan `show()`. |
| `search` | `""` | Apa yang telah diketik untuk mencari di daftar. |
| `framed`, `cursor`, `page_keys` | | Seperti milik [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` adalah apa yang dimuat daftar dan ditampilkan panel info.

`FileInfoPane`:

| Properti | Bawaan | Artinya |
|---|---|---|
| `path` | `""` | Baris pertama: direktori dan wildcard yang didaftar. |
| `item` | `None` | Entri yang dijelaskan di baris kedua: nama, ukuran atau *Direktori*, tanggal. |
| `name_width` | `12` | Lebar kolom nama: nama terpanjang yang didaftar, paling sedikit dua belas. |

Cara panel menuliskan tanggal adalah `FileInfoPane.stamp`, sebuah fungsi atas detik (`DD-MM-YY HH:MM` kecuali
aplikasi menggantinya pada kelas).

## Peristiwa dan tombol

| Tombol | Fungsinya |
|---|---|
| Mengetik | Pindah ke entri pertama yang diawali demikian, huruf besar atau kecil; huruf yang tidak mengawali apa pun diabaikan |
| Backspace | Menarik kembali huruf terakhir yang dicari |
| Up, Down, PgUp, PgDn, Home, End | Bergerak, seperti dalam daftar, dan memulai pencarian dari awal |
| Enter, klik ganda | Memancarkan `ChosenEvent(item)` (`on_chosen`, atau `on_<id>_chosen` pada induknya) |

## Lihat juga

- [`FileList` di referensi pustaka](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
