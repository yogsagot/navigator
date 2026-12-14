<!-- source: f2df04e013b9 -->
# FileDialog

Cả một hộp thoại để đặt tên một tệp, gõ vào hoặc chọn từ thư mục chứa nó: `TFileDialog` của DOS Navigator. Nó gồm
một dòng tên có lịch sử, một [FileList](file-list.md) các thư mục và một danh sách các tệp, một ô thông tin, và các
nút OK, Cancel và Help. Hãy chạy nó, nó trả về đường dẫn đầy đủ, hoặc `None`.

![Hộp thoại tệp liệt kê thư mục của một cuốn sách, con trỏ ở "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Trong markup

Bản thân `FileDialog` là một thành phần markup, nên một hộp thoại cùng hình dạng là một tài liệu kế thừa từ nó. Các
widget con của nó giữ id của chúng: `target` ([Field](field.md) chứa tên), `dirs` và `files` (các danh sách), `info`
(ô thông tin), và `pick`, `abandon` và `helper` (các nút).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## Trong Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

Ví dụ tạo một thư mục riêng để hình ảnh giống nhau ở mọi nơi. Một chương trình thì chỉ định một thư mục thật:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` được await từ một tác vụ (task), không bao giờ bên trong một trình xử lý: một trình xử lý khởi động nó bằng
`self.spawn(open_file(app))` ([Dialog](dialog.md) giải thích lý do).

Tác dụng của OK phụ thuộc vào nội dung dòng tên, được hiểu tương đối với thư mục đang được liệt kê:

- một ký tự đại diện (`*.txt`) liệt kê thư mục qua nó, và hộp thoại vẫn mở;
- một thư mục thì được liệt kê, và hộp thoại vẫn mở;
- một tên trong một thư mục tồn tại sẽ đóng hộp thoại với đường dẫn đó;
- mọi trường hợp khác được báo lỗi, và dòng phải được gõ lại.

Danh sách nào đang có bàn phím sẽ đưa mục của nó vào dòng tên và ô thông tin khi con trỏ di chuyển. Đường dẫn đầy đủ
được ghi vào lịch sử `history_id`, nên `▐↓▌` của dòng thả xuống các tệp đã mở trước đó.

## Hàm khởi tạo

| Từ khóa | Mặc định | Ý nghĩa |
|---|---|---|
| `title` | `"Open file"` | Tiêu đề của khung. |
| `label` | `"~N~ame"` | Tên gọi của dòng tên. |
| `history_id` | `""` | Lịch sử mà đường dẫn đầy đủ được ghi vào; `▐↓▌` của dòng thả nó xuống. |
| `directory` | thư mục hiện tại | Thư mục được liệt kê đầu tiên. |
| `wildcard` | `"*"` | Những tệp nào được liệt kê. |
| `hidden` | `False` | Liệu các tên bắt đầu bằng dấu chấm có được liệt kê hay không. |
| `ok_text` | `"O~K~"` | Chú thích của nút OK (*Mở*, *Lưu*). |
| `unlisted` | `None` | Một nơi hộp thoại này không thể liệt kê (ổ đĩa của chương trình khác): các danh sách để trống, và dòng được trả về đúng như đã gõ. |

Sau khi khởi tạo, `directory` và `wildcard` là những gì được liệt kê, còn `file_name()` là dòng dưới dạng đường dẫn
đầy đủ.

## Phím

| Phím | Tác dụng |
|---|---|
| Enter, hoặc nhấp đúp trong một danh sách | OK |
| Tab, Shift+Tab | Điều khiển tiếp theo hoặc trước đó; danh sách *Tệp* trống được bỏ qua |
| Left, Right | Điều khiển trước đó hoặc tiếp theo, trừ khi dòng tên đang có bàn phím |
| Down trong dòng tên | Thả xuống lịch sử của nó |
| Gõ trong một danh sách | Tìm kiếm trong đó ([FileList](file-list.md)) |
| F1, Help | Lệnh `Help`, để ứng dụng xử lý |

## Xem thêm

- [`FileDialog` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
