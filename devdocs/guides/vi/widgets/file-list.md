<!-- source: cef12f25ee01 -->
# FileList

Một trong các danh sách của hộp thoại tệp, danh sách tệp hoặc danh sách thư mục: `TFileList` và `TDirectoryList`
của DOS Navigator. Nó là một [ListViewer](list-viewer.md) gồm các bản ghi `FileItem`, tên thư mục kết thúc bằng `/`,
và gõ phím sẽ tìm trong nó. Bên cạnh nó là `FileInfoPane`, hai dòng dưới các danh sách của hộp thoại tệp cho biết
chúng đang ở đâu và con trỏ đang đứng trên gì.

![Thư mục và tệp trong hai danh sách, ô thông tin bên dưới mô tả "notes.md"](../../en/widgets/shots/file-list.svg)

## Trong markup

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

Các danh sách được điền từ Python bằng `show(items)`, hàm này liệt kê từ đầu và bắt đầu lại việc tìm kiếm. Enter
hoặc nhấp đúp phát ra `ChosenEvent` kèm mục, tới nửa Python dưới dạng `on_files_chosen` và `on_dirs_chosen`. Ô thông
tin theo bất cứ gì chương trình đặt vào `item` của nó. [FileDialog](file-dialog.md) là tất cả những thứ này đã được
nối sẵn.

## Trong Python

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

Một chương trình thường đọc một thư mục thật bằng `scan(directory, wildcard, hidden)`, hàm này trả về cả hai nửa:
các tệp khớp mẫu ký tự đại diện, theo tên, và các thư mục với `..` đứng đầu. Nó chờ đĩa, nên hãy đọc nó trên một
luồng, như `FileDialog` làm qua [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Các `FileItem` được liệt kê; điền bằng `show()`. |
| `search` | `""` | Những gì đã gõ để tìm trong danh sách. |
| `framed`, `cursor`, `page_keys` | | Như của [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` là thứ một danh sách chứa và ô thông tin hiển thị.

`FileInfoPane`:

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `path` | `""` | Dòng đầu tiên: thư mục và mẫu ký tự đại diện được liệt kê. |
| `item` | `None` | Mục được mô tả trên dòng thứ hai: tên, kích thước hoặc *Thư mục*, ngày. |
| `name_width` | `12` | Độ rộng cột tên: tên dài nhất được liệt kê, ít nhất mười hai. |

Cách ô thông tin viết một ngày là `FileInfoPane.stamp`, một hàm của số giây (`DD-MM-YY HH:MM` trừ khi ứng dụng thay
nó trên lớp).

## Sự kiện và phím

| Phím | Tác dụng |
|---|---|
| Gõ phím | Chuyển tới mục đầu tiên bắt đầu như vậy, không phân biệt hoa thường; một chữ cái không mục nào bắt đầu bằng thì bị bỏ qua |
| Backspace | Bỏ chữ cái tìm kiếm cuối cùng |
| Up, Down, PgUp, PgDn, Home, End | Di chuyển như trong một danh sách, và bắt đầu lại việc tìm kiếm |
| Enter, nhấp đúp | Phát ra `ChosenEvent(item)` (`on_chosen`, hoặc `on_<id>_chosen` trên widget cha) |

## Xem thêm

- [`FileList` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
