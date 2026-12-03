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

## Xem trước song song

*Soạn thảo > Tùy chọn > Xem trước song song* (`Ctrl+Shift+P`, hoặc `‖` trên khung dưới) hiển thị một tệp Markdown
hoặc HTML ở dạng đã kết xuất bên phải văn bản của nó, như [chế độ xem markup](viewer.md#những-gì-được-hiển-thị-đặc-biệt) của
`F3` hiển thị, và cập nhật theo những gì bạn gõ. Phía kết xuất đi theo văn bản: phần trên cùng của nó là phần chứa
dòng văn bản đầu tiên trên màn hình. Kéo đường ngăn giữa hai bên để làm một bên rộng hơn; nhấp đúp sẽ chia lại đều hai
bên. Mục này bị làm mờ đối với các tệp khác. Một tệp mở lại với chế độ chia như khi bạn để lại.

![Trình soạn thảo với một tệp Markdown: văn bản ở bên trái, cùng các ghi chú đó đã kết xuất ở bên phải](shots/editor-preview.svg)

## Máy chủ ngôn ngữ

Máy chủ ngôn ngữ (language server) là một chương trình hiểu một ngôn ngữ -- Python, C, Rust, Go, TypeScript và các
ngôn ngữ khác -- và cho biết văn bản có lỗi gì ngay khi nó đang được viết. Khi bật *Soạn thảo > Tùy chọn > Máy chủ
ngôn ngữ*, trình soạn thảo mở văn bản trên máy chủ dành cho loại tệp của nó, gửi tới đó những gì bạn gõ, và gạch chân
những gì máy chủ báo về. Khi bật *Số dòng*, một dấu bên cạnh số dòng cho biết tình trạng của dòng: lỗi, cảnh báo hoặc
ghi chú.

Máy chủ cũng biết các tên trong văn bản: mỗi tên được định nghĩa ở đâu, được dùng ở đâu, và là gì.

| Phím | Tác dụng |
|---|---|
| `Alt+Down` | Đến vấn đề tiếp theo, quay vòng về vấn đề đầu tiên; thông báo của nó hiện thoáng qua |
| `Alt+Up` | Đến vấn đề trước đó |
| `F12` | Đến nơi tên dưới con trỏ được định nghĩa, mở tệp của nó nếu đó là tệp khác -- trong một dự án, thì trong một thẻ của cửa sổ dự án; nếu có nhiều nơi, chúng được đưa ra trong một hộp thoại |
| `Shift+F12` | Mọi nơi tên dưới con trỏ được dùng, trong một hộp thoại; chọn một nơi để đến đó |
| `Ctrl+Alt+Left` | Quay lại nơi đã rời đi ở lần `F12` hoặc tham chiếu gần nhất; nhấn lần nữa để về nơi trước đó |
| `Ctrl+Shift+I` | Những gì máy chủ nói về tên dưới con trỏ -- kiểu của nó, tài liệu của nó -- hiện bên cạnh, cho tới phím kế tiếp |
| `Ctrl+Space` | Các tên có thể đặt tại con trỏ, trong một hộp bên dưới nó; gõ tiếp để thu hẹp danh sách, `Enter` đặt tên được chọn vào chỗ tên đang gõ dở. Nếu chỉ có một tên, nó được chèn ngay |
| `Ctrl+Shift+Space` | Lời gọi hàm chứa con trỏ: các tham số của nó, tham số đang gõ được làm nổi bật |
| `Ctrl+Alt+L` | Trình bày lại văn bản theo cách của máy chủ: thụt lề, khoảng trống, ngắt dòng. Khi có khối đã đánh dấu, chỉ các dòng của khối, nếu máy chủ làm được |
| `Shift+F6` | Đổi tên cái tên dưới con trỏ: nó hỏi tên mới, rồi đổi ở mọi nơi tên đó được dùng |
| `Alt+Enter` | Những gì máy chủ đề nghị làm ở đây -- sửa vấn đề dưới con trỏ, dọn dẹp các import -- trong một hộp thoại; chọn một để thực hiện |

Những thay đổi này được thực hiện trong trình soạn thảo, không bao giờ ghi thẳng xuống đĩa: một tệp chưa mở mà thay
đổi chạm tới sẽ được mở trong một cửa sổ riêng, văn bản được thay đổi và để chưa lưu, để bạn có thể xem rồi lưu nó --
hoặc hoàn tác ở đó, mỗi tệp một bước. Một lần hoàn thành tên cần thêm import cũng mang import đó theo, trong cùng một
bước hoàn tác.

Một số việc tự diễn ra khi bạn gõ: sau dấu `.` hộp tên sẽ mở ra, và sau dấu `(` các tham số của lời gọi hiện bên cạnh
con trỏ và đi theo bạn từ tham số này sang tham số kế tiếp khi bạn gõ dấu phẩy -- những ký tự nào làm việc này là do
máy chủ quyết định.

Tất cả đều có trong *Soạn thảo > Máy chủ ngôn ngữ* và, khi nhấp chuột phải trong văn bản, trong *Công cụ máy chủ ngôn
ngữ*, cùng với *Các vấn đề* (`Ctrl+Alt+P`), mục liệt kê mọi vấn đề trong một hộp thoại để chọn một. Để chuột dừng
trên một từ bị gạch chân cũng hiện thông báo của nó. `Ctrl+Shift+I` và `Ctrl+Shift+Space` chỉ tới được Navigator
trong một terminal hỗ trợ giao thức bàn phím kitty; ở nơi khác hãy dùng menu.

Tùy chọn này tắt đối với một trình soạn thảo mới; *Máy chủ ngôn ngữ* trong *Tùy chọn > Cấu hình > Soạn thảo/Xem* bật
nó cho mọi trình soạn thảo. Máy chủ nào chạy cho tệp nào được quy định trong `lsp.ini`, nằm cạnh `navigator.ini`, tệp
mà *Tùy chọn > Sửa tệp máy chủ ngôn ngữ* mở ra:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Mỗi mục (section) là một [mặt nạ tệp](panels.md#mặt-nạ-tệp); mục đầu tiên khớp với tệp sẽ chọn máy chủ.
- `command` là dòng lệnh của máy chủ. Để trống, hoặc `none`, nghĩa là không có máy chủ cho những tệp đó.
- `language` là tên ngôn ngữ theo cách các máy chủ gọi nó.
- `roots` nêu các tệp hoặc thư mục đánh dấu thư mục gốc của một dự án, được tìm từ thư mục của tệp đi lên. Mỗi dự án
  khởi động máy chủ một lần và mọi tệp trong dự án dùng chung nó, và máy chủ được dừng một phút sau khi tệp cuối cùng
  của nó được đóng.

Tệp này liệt kê các máy chủ thông dụng: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` và `jdtls`. Chúng không phải là một phần của Navigator: hãy cài những
máy chủ bạn muốn. Một máy chủ chưa được cài sẽ được báo một lần, khi một tệp lần đầu cần đến nó. Chỉ các tệp trên đĩa
mới được mở trên máy chủ; một tệp trên ổ đĩa từ xa hoặc trong tệp nén được soạn thảo như trước.

## Dự án

![Một dự án: cây thư mục của nó ở bên trái, hai tệp trong các thẻ, và văn bản của tệp thứ hai](shots/project.svg)

*Tệp > Dự án > Mở* chọn một thư mục từ một [cây thư mục](trees.md#đổi-thư-mục) và mở nó thành một dự án: một cửa
sổ trình soạn thảo với các tệp của thư mục trong một cây ở bên trái và một thẻ cho mỗi tệp đang mở ở phía trên văn
bản. Thư mục có thể nằm trên đĩa hoặc ở bất kỳ nơi nào một bảng tới được, chẳng hạn một máy chủ SFTP, một tệp nén hay
một container; một tệp từ ổ đĩa khác được lấy về và đưa trở lại khi bạn lưu, như `F4` làm ở đó.

| Phím hoặc chuột | Tác dụng |
|---|---|
| `Enter` hoặc nhấp đúp vào một tệp trong cây | Mở nó trong một thẻ, hoặc đưa thẻ của nó lên trước |
| `Enter` trên một thư mục, `+`, `-` | Mở hoặc đóng nhánh |
| `Alt+F1` | Chuyển qua lại giữa cây và văn bản |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Thẻ tiếp theo, thẻ trước đó |
| Nhấp vào một thẻ | Hiển thị tệp của thẻ đó |
| Nhấp vào `×` của một thẻ | Đóng thẻ; nếu văn bản đã thay đổi, nó hỏi trước |
| Kéo một thẻ | Di chuyển thẻ dọc theo dải thẻ |
| Nhấp chuột phải vào một thẻ | *Đóng*, *Đóng tất cả*, *Đóng các thẻ khác* |
| Kéo đường ngăn giữa cây và văn bản | Làm cây rộng hơn hoặc hẹp hơn; nhấp đúp sẽ đưa nó về như cũ |
| `Ctrl+R`, `Ctrl+H` trong cây | Đọc lại cây; hiện hoặc ẩn các tệp bắt đầu bằng dấu chấm |

Mỗi thẻ giữ con trỏ, khối, điểm đánh dấu và lịch sử hoàn tác riêng, và `F2`, tìm kiếm cùng menu *Soạn thảo* tác động
lên thẻ đang hiển thị. `Ctrl+F2` lưu mọi thẻ đã thay đổi. Khi đóng cửa sổ, nó lần lượt hỏi về từng tệp đã thay đổi.

*Tệp > Dự án > Danh sách* liệt kê các dự án đã mở trước đây, mới nhất trước, như danh sách các tệp đã soạn thảo trước
đây (`Space` ghim một dự án, `Delete` xóa nó khỏi danh sách). Một dự án mở lại như khi bạn để lại: các thẻ của nó, thẻ
đang hiển thị, vị trí trong từng tệp, độ rộng của cây và các nhánh đang mở. Năm dự án được mở gần nhất cũng được liệt
kê ở cuối chính menu *Dự án*, đánh số từ `1` đến `5`.
