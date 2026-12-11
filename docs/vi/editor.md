# Trình soạn thảo

`F4` mở tệp dưới con trỏ trong trình soạn thảo. Mọi lệnh cũng có trong menu *Soạn thảo*, menu này nằm trên thanh menu
khi một trình soạn thảo đang mở.

![Trình soạn thảo với một tệp Python: văn bản được tô màu, và dòng, cột, kiểu xuống dòng cùng bảng mã ở khung dưới](shots/editor.svg)

## Phím

| Phím | Tác dụng |
|---|---|
| `F2` | Lưu |
| `Shift+F2` | Lưu dưới một tên khác |
| `Ctrl+F4` | Đóng trình soạn thảo; nếu văn bản đã thay đổi, nó hỏi trước |
| `Alt+Backspace` | Hoàn tác |
| `Alt+Shift+Backspace` | Làm lại |
| `Ctrl+Y` | Xóa dòng |
| `Ctrl+Backspace` | Xóa từ bên trái |
| `Ctrl+N` | Chèn một dòng |
| `F7`, `Ctrl+F7` | [Tìm và thay thế](#tìm-và-thay-thế) |
| `Alt+G` | [Đến một dòng](#đến-một-dòng) |
| `Alt+PgUp` | Liệt kê các tệp đã soạn thảo trước đây |

## Mở một tệp

| Phím hoặc mục | Những gì nó mở |
|---|---|
| `F4` | Tệp dưới con trỏ |
| `Alt+F4`, `Ctrl+K`, *Tệp > Sửa > Trình soạn thảo khác* | Tệp dưới con trỏ trong trình soạn thảo kia: xem bên dưới |
| `Shift+F4`, *Tệp > Sửa > Sửa tệp mới* | Một tệp bạn đặt tên trong [hộp chọn tệp](dialogs.md#chọn-một-tệp). Một tên chưa tồn tại sẽ được tạo khi bạn lưu |
| *Tệp > Sửa > Mở* | Một tệp bạn chọn trong hộp chọn tệp, không cần đến trình quản lý tệp. Một tên chưa tồn tại sẽ được tạo khi bạn lưu |
| `Alt+PgUp` | Một tệp từ danh sách các tệp đã soạn thảo trước đây |

`F4` dùng trình soạn thảo của Navigator, còn *Trình soạn thảo khác* dùng một chương trình khác: chương trình mà
`editors.ini` chỉ định cho tệp đó ([liên kết tệp](user-menu.md#liên-kết-tệp)), nếu không thì là danh sách các
trình soạn thảo đã cài chạy trong terminal, chẳng hạn `vim` hay `nano`, và trình bạn chọn sẽ chạy trong một cửa sổ
riêng. Khi bỏ chọn *Trình soạn thảo tích hợp* trên trang [Hệ thống](settings.md#hệ-thống) của phần cài đặt, hai phím
này đổi chỗ cho nhau: `F4` chạy chương trình của `editors.ini`, nếu không thì `$EDITOR`, còn *Trình soạn thảo khác*
dùng trình soạn thảo của Navigator. `Ctrl+K` có mặt vì nhiều trình quản lý cửa sổ đóng terminal khi nhấn `Alt+F4`.

`F4` trên một thư mục mở [thuộc tính tệp](file-operations.md#thuộc-tính-tệp) của nó.

Một tệp đã được soạn thảo trước đây sẽ mở ra ở đúng chỗ bạn đã dừng.

## Khối và bộ nhớ tạm

Giữ `Shift` trong khi di chuyển con trỏ, hoặc kéo bằng chuột, để đánh dấu một khối.

| Phím | Tác dụng |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Sao chép khối |
| `Shift+Del`, `Ctrl+X` | Cắt khối |
| `Shift+Ins`, `Ctrl+V` | Dán |
| `Ctrl+Del` | Xóa khối |
| `Alt+Shift+I`, `Alt+Shift+O` | Thụt lề và bỏ thụt lề khối |
| `Alt+Shift+U`, `Alt+Shift+L` | Chuyển khối thành chữ hoa, chữ thường |
| `Alt+T` | Sắp xếp các dòng của khối |
| `Alt+H` | Ẩn hoặc hiện khối |

[Sao chép và dán](clipboard.md) giải thích phím sao chép và dán nào hoạt động trong terminal nào.

Menu con *Tùy chọn* bật tắt cách hoạt động của cửa sổ này, chẳng hạn tự động thụt lề, số dòng và tô sáng cú pháp.
Một trình soạn thảo mới bắt đầu với những gì được đặt trên trang [Soạn thảo/Xem](settings.md#soạn-thảoxem) của phần
cài đặt.

## Tìm và thay thế

`F7` tìm văn bản và `Ctrl+F7` thay thế nó. `Shift+F7` lặp lại lần tìm cuối, kể cả phần thay thế.

Hộp thoại mở ra với một phỏng đoán về thứ bạn đang tìm: văn bản đã đánh dấu nếu nó nằm trên một dòng, nếu không thì
từ dưới con trỏ.

![Hộp thoại Thay thế của trình soạn thảo: chuỗi cần tìm, văn bản mới, các tùy chọn, hướng, phạm vi và điểm bắt đầu](shots/editor-replace.svg)

- *Chuỗi tìm* là văn bản cần tìm. `Down` trên dòng đó mở lịch sử các lần tìm trước.
- *Văn bản mới*, khi thay thế, là thứ được đặt vào chỗ đó.

### Tùy chọn

- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường.
- *Chỉ nguyên từ* bỏ qua một kết quả khớp là một phần của từ dài hơn.
- *Hỏi khi thay* hỏi trước mỗi lần thay thế: *Có*, *Không*, *Tất cả* cho lần này và mọi lần sau, hoặc *Hủy*.

### Tìm ở đâu

- *Hướng*: *Tiến* về phía cuối văn bản, hoặc *Lùi* về phía đầu văn bản.
- *Phạm vi*: *Toàn bộ* tìm trong toàn bộ văn bản, *Văn bản đã chọn* chỉ trong khối đã đánh dấu.
- *Điểm bắt đầu*: *Cả phạm vi* bắt đầu từ đầu phạm vi, *Từ con trỏ* bắt đầu tại con trỏ.

### Thay thế

*OK* thay thế kết quả khớp đầu tiên. *Thay hết* thay thế mọi kết quả, và cho biết đã thay bao nhiêu. Mỗi lần thay
thế có thể được hoàn tác riêng.

### Thanh tìm kiếm

`Ctrl+F` và `Ctrl+R` mở một thanh bên trong cửa sổ trình soạn thảo thay cho hộp thoại. Nó tìm ngay khi bạn gõ, tô
sáng mọi kết quả khớp trên màn hình, và có thể tìm theo biểu thức chính quy.

## Đến một dòng

![Hộp thoại Đến dòng với 120, số gõ lần trước, trong dòng nhập](shots/go-to-line.svg)

`Alt+G` hỏi một số dòng và đặt con trỏ lên dòng đó. Các dòng được đếm từ 1. Hộp thoại mở ra với số bạn đã gõ lần
trước.

## Lề

![Hộp thoại Lề định dạng: lề trái 0, lề phải 72 và thụt đầu đoạn 4](shots/margins.svg)

*Soạn thảo > Đoạn văn > Lề* đặt ba con số mà việc định dạng đoạn văn hoạt động trong khoảng giữa chúng. Chúng chỉ áp
dụng cho cửa sổ trình soạn thảo này; giá trị ban đầu lấy từ phần thiết lập trình soạn thảo.

- *Lề trái* là cột mà mọi dòng bắt đầu.
- *Lề phải* là cột cuối cùng một dòng có thể chạm tới.
- *Đoạn văn* là cột mà dòng đầu tiên của một đoạn văn bắt đầu.

Để định dạng một đoạn văn, hãy đánh dấu nó thành một khối rồi nhấn `Alt+J` để căn đều hai bên, `Alt+L` để căn theo lề
trái, `Alt+R` theo lề phải, hoặc `Alt+C` để căn giữa. Cả khối được coi là một đoạn văn.

## Tô sáng cú pháp

Trình soạn thảo và trình xem tô màu văn bản của một chương trình, một trang web, một tệp cấu hình và nhiều loại khác
theo vai trò của từng phần. Một tệp được tô màu kiểu nào là do tên của nó quyết định, trong `highlight.ini`, và với
một script không có phần mở rộng quen thuộc thì do dòng đầu tiên của nó, chẳng hạn `#!/bin/sh`: *Tùy chọn > Sửa tệp
tô sáng* mở tệp đó trong trình soạn thảo.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Mỗi mục (section) là một [mặt nạ tệp](panels.md#mặt-nạ-tệp). Mục đầu tiên khớp với tệp và có nêu `lexer` sẽ chọn
  ngôn ngữ; một tệp không mục nào nhận thì để Pygments đoán.
- `lexer` nêu tên ngôn ngữ, theo cách Pygments gọi nó (`python3 -m pygments -L lexers` liệt kê chúng). `none` không
  tô màu gì; `auto` để Pygments đoán từ tên và nội dung.
- Một mục cũng có thể đặt các tùy chọn của trình soạn thảo cho những tệp đó, dưới tên chúng có trong mục `[editor]`
  của `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` và các tùy chọn khác. Mỗi tùy chọn lấy từ mục khớp đầu tiên có đặt nó. Chính các chú thích trong tệp
  liệt kê đầy đủ chúng. Một tệp đã soạn thảo trước đây giữ các tùy chọn nó có khi được đóng lại.

Cho riêng một cửa sổ, *Soạn thảo > Loại tệp* (`Ctrl+Shift+H`) chọn một ngôn ngữ khác, và *Soạn thảo > Tùy chọn > Tô
sáng cú pháp* tắt và bật việc tô màu. Màu sắc là của chủ đề.
