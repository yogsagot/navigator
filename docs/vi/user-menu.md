# Menu người dùng và liên kết tệp

## Menu người dùng

`F2` mở một menu gồm các lệnh của riêng bạn. Navigator tìm tệp có tên `.navigator-menu.ini` trong thư mục của bảng
và trong từng thư mục phía trên nó; đó là menu *cục bộ*. Khi không có tệp nào, Navigator dùng menu *toàn cục*,
`menu.ini` trong thư mục cấu hình của Navigator.

![Menu người dùng đi kèm Navigator: bốn lệnh và năm menu con](shots/user-menu.svg)

Trong menu, `F2` chuyển giữa menu cục bộ và menu toàn cục, còn `F4` mở menu đang hiển thị trong trình soạn thảo.
*Tùy chọn > Định nghĩa menu toàn cục* và *Định nghĩa menu cục bộ* cũng dùng để sửa chúng.

### Viết một menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` là một mục. Các dòng thụt lề bên dưới là thêm các lệnh cho cùng mục đó.
- `[Name]` bắt đầu một menu con, và `[Name/Inner]` là một menu con nằm bên trong nó.
- Một dòng chỉ có `-` là dòng phân cách.
- `~` đặt trước một chữ cái biến chữ đó thành phím nóng của mục. Một nhãn bắt đầu bằng `F1` đến `F12` và một dấu
  cách được chọn bằng phím đó.

Các ký hiệu sau thay cho tệp dưới con trỏ trong bảng hoạt động:

| Bạn viết | Được thay bằng |
|---|---|
| `!` | Tên không có phần mở rộng |
| `.!` | Phần mở rộng, kèm dấu chấm |
| `!.!` | Toàn bộ tên |
| `!\` | Thư mục, kết thúc bằng `/` |
| `!/` | Thư mục, không có `/` ở cuối |
| `!!` | Một dấu `!` |

Các ký hiệu tương tự với `$` thay cho `!` đại diện cho tệp trong bảng kia, vì vậy hãy viết `$$` khi bạn cần một dấu
`$` thật. `%1` là một tệp liệt kê tên các tệp đã đánh dấu của bảng hoạt động, và `%2` là của bảng kia.

`%3` đến `%9` là những từ bạn được hỏi khi mục chạy. Một dòng `<Title` đặt tiêu đề cho câu hỏi, và `<=text` điền
sẵn một câu trả lời để bắt đầu.

Tên được đặt trong dấu ngoặc kép cho shell ở những chỗ cần thiết, vì vậy đừng tự đặt dấu ngoặc quanh chúng. Các
lệnh chạy trong shell của bảng điều khiển, như thể bạn đã tự gõ chúng.

## Liên kết tệp

Năm tệp khác trong thư mục cấu hình cho biết cách xử lý từng loại tệp. Mỗi tệp có một phần (section) cho mỗi mặt
nạ tệp.

| Tệp | Quyết định điều gì | Sửa từ |
|---|---|---|
| `extensions.ini` | `Enter` chạy gì cho một tệp | *Tùy chọn > Sửa tệp đuôi tệp* |
| `viewers.ini` | `F3` chạy gì thay cho trình xem | *Tùy chọn > Trình xem* |
| `editors.ini` | `F4` chạy gì thay cho trình soạn thảo | *Tùy chọn > Trình soạn thảo* |
| `quickrun.ini` | `Ctrl+Shift+F1` đến `Ctrl+Shift+F10` chạy gì | *Tùy chọn > Sửa tệp quick run* |
| `highlight.ini` | Trình soạn thảo và trình xem tô màu một tệp như thế nào, và các tùy chọn của trình soạn thảo cho tệp đó | *Tùy chọn > Sửa tệp tô sáng* |

`Alt+F3` luôn dùng trình xem riêng của Navigator. `Alt+F4` dùng chương trình của `editors.ini` khi `F4` dùng trình
soạn thảo của Navigator, và ngược lại; xem [trình soạn thảo](editor.md#mở-một-tệp). Mỗi tệp được ghi sẵn các
ví dụ vào lần đầu Navigator khởi động. `highlight.ini` được mô tả trong phần [Tô sáng
cú pháp](editor.md#tô-sáng-cú-pháp).
