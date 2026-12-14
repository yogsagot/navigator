<!-- source: cef12f25ee01 -->
# FileList

Bir dosya iletişim kutusunun listelerinden biri, dosyaları ya da dizinleri: DOS Navigator'ın `TFileList` ve
`TDirectoryList`'i. `FileItem` kayıtlarından oluşan bir [ListViewer](list-viewer.md)'dır; bir dizinin adı `/` ile
biter ve yazmak listede arama yapar. Yanına `FileInfoPane` gelir: bir dosya iletişim kutusunun listelerinin altında,
nerede olduklarını ve imlecin neyin üzerinde olduğunu söyleyen iki satır.

![İki listede dizinler ve dosyalar, altlarındaki bilgi bölmesi "notes.md" dosyasını anlatıyor](../../en/widgets/shots/file-list.svg)

## İşaretleme dilinde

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

Listeler Python'dan `show(items)` ile doldurulur; bu, listeyi en baştan gösterir ve aramayı yeniden başlatır. Enter
ya da çift tıklama öğeyle birlikte `ChosenEvent` yayar; bu Python yarısına `on_files_chosen` ve `on_dirs_chosen`
olarak ulaşır. Bölme, programın `item` özelliğine ne koyduysa onu izler. [FileDialog](file-dialog.md) bunların
hepsinin birbirine bağlanmış halidir.

## Python'da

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

Bir program genellikle gerçek bir dizini `scan(directory, wildcard, hidden)` ile okur; bu her iki yarıyı da yanıt
olarak verir: joker karakterle eşleşen dosyalar, ada göre, ve `..` başta olmak üzere dizinler. Diski beklediği için
onu bir iş parçacığında okuyun, `FileDialog`'un [`Background`](../../../reference/navml/background.md#background)
aracılığıyla yaptığı gibi:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Listelenen `FileItem`'lar; `show()` ile doldurun. |
| `search` | `""` | Listede aramak için yazılmış olan. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)'ınkiler gibi. |

`FileItem(name, is_dir, size=0, mtime=0.0)`, bir listenin tuttuğu ve bölmenin gösterdiği şeydir.

`FileInfoPane`:

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `path` | `""` | İlk satır: listelenen dizin ve joker karakter. |
| `item` | `None` | İkinci satırda anlatılan girdi: ad, boyut ya da *Dizin*, tarih. |
| `name_width` | `12` | Ad sütununun genişliği: listelenen en uzun ad, en az on iki. |

Bölmenin bir tarihi nasıl yazdığı, saniyelerin bir fonksiyonu olan `FileInfoPane.stamp`'tir (uygulama onu sınıf
üzerinde değiştirmedikçe `DD-MM-YY HH:MM`).

## Olaylar ve tuşlar

| Tuş | Ne yapar |
|---|---|
| Yazmak | Büyük ya da küçük harf fark etmeksizin, böyle başlayan ilk girdiye gider; hiçbir şeyin başlamadığı bir harf yok sayılır |
| Backspace | Aranan son harfi geri alır |
| Up, Down, PgUp, PgDn, Home, End | Bir listedeki gibi hareket eder ve aramayı yeniden başlatır |
| Enter, çift tıklama | `ChosenEvent(item)` yayar (`on_chosen` ya da üst öğede `on_<id>_chosen`) |

## Ayrıca bakınız

- [`FileList`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
