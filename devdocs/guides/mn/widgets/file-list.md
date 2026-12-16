<!-- source: cef12f25ee01 -->
# FileList

Файл сонгох харилцах цонхны жагсаалтуудын нэг, түүний файлууд эсвэл хавтаснууд: DOS Navigator-ийн `TFileList` ба `TDirectoryList`. Энэ нь `FileItem` бичлэгүүдийн [ListViewer](list-viewer.md) бөгөөд хавтасны нэр `/`-ээр төгсдөг, бичихэд түүн дотор хайна. Түүний хажууд `FileInfoPane` байрлана: файл сонгох харилцах цонхны жагсаалтуудын доорх, тэдгээр нь хаана байгаа ба заагч юун дээр байгааг хэлдэг хоёр мөр.

![Хоёр жагсаалт дахь хавтас ба файлууд, доор нь "notes.md"-г тайлбарласан мэдээллийн хэсэг](../../en/widgets/shots/file-list.svg)

## Тэмдэглэгээнд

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

Жагсаалтуудыг Python-оос `show(items)`-ээр дүүргэнэ: энэ нь дээрээс нь жагсааж, хайлтыг шинээр эхлүүлнэ. Enter эсвэл давхар дарах нь зүйлтэй нь `ChosenEvent` илгээх ба энэ нь Python хагаст `on_files_chosen` ба `on_dirs_chosen` болж хүрнэ. Хэсэг нь програмын `item`-д юу ч тавьсныг дагана. [FileDialog](file-dialog.md) бол энэ бүгдийг холбосон нь.

## Python-д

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

Програм ихэвчлэн жинхэнэ хавтсыг `scan(directory, wildcard, hidden)`-ээр уншдаг бөгөөд энэ нь хоёр хагасыг хоёуланг нь буцаана: орлуулагч тэмдэгтэд тохирох файлуудыг нэрээр нь, мөн `..`-ийг эхэнд нь тавьсан хавтаснуудыг. Энэ нь дискийг хүлээдэг тул `FileDialog`-ийн [`Background`](../../../reference/navml/background.md#background)-ээр хийдгийн адил урсгал (thread) дээр уншина уу:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `[]` | Жагсаасан `FileItem`-ууд; `show()`-ээр дүүргэнэ. |
| `search` | `""` | Жагсаалтад хайхаар бичсэн зүйл. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)-ийнхтэй адил. |

`FileItem(name, is_dir, size=0, mtime=0.0)` бол жагсаалтын агуулж, хэсгийн харуулдаг зүйл.

`FileInfoPane`:

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `path` | `""` | Эхний мөр: жагсаасан хавтас ба орлуулагч тэмдэгт. |
| `item` | `None` | Хоёр дахь мөрөнд тайлбарласан бичлэг: нэр, хэмжээ эсвэл *Хавтас*, огноо. |
| `name_width` | `12` | Нэрийн баганын өргөн: жагсаасан хамгийн урт нэр, хамгийн багадаа арван хоёр. |

Хэсэг огноог хэрхэн бичих нь `FileInfoPane.stamp`, секундээс хамаарах функц (програм үүнийг класс дээр солихгүй бол `DD-MM-YY HH:MM`).

## Үйл явдал ба товчнууд

| Товч | Юу хийдэг |
|---|---|
| Бичих | Ингэж эхэлдэг эхний бичлэг рүү шилжинэ, том жижиг үсгийг ялгахгүй; юу ч эхэлдэггүй үсгийг үл тооно |
| Backspace | Хайсан сүүлийн үсгийг буцаана |
| Up, Down, PgUp, PgDn, Home, End | Жагсаалтын адил шилжиж, хайлтыг шинээр эхлүүлнэ |
| Enter, давхар дарах | `ChosenEvent(item)` илгээнэ (`on_chosen`, эсвэл эцэг дээр `on_<id>_chosen`) |

## Мөн үзнэ үү

- [Сангийн лавлах дахь `FileList`](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
