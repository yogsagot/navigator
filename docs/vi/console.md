# Dòng lệnh và bảng điều khiển

Bên dưới các bảng là dòng lệnh, và phía sau các cửa sổ là bảng điều khiển (console): một terminal trong đó shell
của bạn chạy.

## Dòng lệnh

Mọi thứ bạn gõ khi một bảng đang giữ bàn phím đều đi vào dòng lệnh. `Enter` chạy nó trong shell, tại thư mục của
bảng hoạt động, và kết quả xuất hiện trong bảng điều khiển.

![Dòng lệnh với 'cat s' đã gõ và danh sách hai tên có thể hoàn thành nó](shots/completion.svg)

| Phím | Chức năng |
|---|---|
| `Enter` | Chạy lệnh |
| `Ctrl+Enter` | Đưa tên của tệp dưới con trỏ vào dòng lệnh |
| `Ctrl+E`, `Ctrl+X` | Gọi lại lệnh trước và lệnh sau |
| `Tab` | Hoàn thành từ đang gõ, khi dòng có văn bản |
| `Esc` | Xóa dòng |

Khi dòng có văn bản, `Left`, `Right`, `Home` và `End` dùng để sửa nó. `Enter` trên một chương trình trong bảng sẽ
chạy chương trình đó.

Sau mỗi lệnh, các bảng đọc lại thư mục của mình, và bảng hoạt động đi theo shell nếu lệnh đã đổi thư mục.

## Bảng điều khiển

`Ctrl+O` ẩn các cửa sổ và hiển thị bảng điều khiển; nhấn `Ctrl+O` lần nữa để đưa chúng trở lại. Khi các cửa sổ bị
ẩn, các phím đi tới shell, hoặc tới chương trình đang chạy trong đó.

![Bảng điều khiển: hai lệnh gõ tại dấu nhắc của shell, ls -l và git status --short, cùng kết quả của chúng, và dòng lệnh ở dưới cùng](shots/console.svg)

`Shift+PgUp` và `Shift+PgDn` cuộn ngược lại những gì bảng điều khiển đã hiển thị, còn `Shift+Up` và `Shift+Down`
cuộn từng dòng.

Khi một chương trình đang chạy trong bảng điều khiển, nó nhận mọi phím, kể cả `F1` và `F10`; hãy thoát chương
trình theo cách riêng của nó trước.

## Lệnh trong cửa sổ

Một lệnh có thể chạy trong cửa sổ riêng, bên cạnh các bảng, thay vì trong bảng điều khiển. Hãy bắt đầu dòng lệnh
bằng `&`, hoặc nhấn `Shift+Enter` thay cho `Enter`.

![Một shell từ xa trong cửa sổ có tiêu đề ssh backup@files.example.org: lời chào của máy chủ và lệnh df cùng kết quả của nó](shots/command-window.svg)

Chương trình trong cửa sổ nhận mọi phím, trừ những phím đưa một cửa sổ khác lên trước. Khi chương trình kết thúc,
cửa sổ giữ lại kết quả của nó và tiêu đề cho biết chương trình đã kết thúc ra sao; `Esc` hoặc `Enter` đóng cửa sổ.
Đóng cửa sổ khi chương trình đang chạy sẽ kết thúc chương trình.

*Tiện ích > Shell từ xa* mở một shell trên máy chủ, trong container hoặc trên thiết bị trong một cửa sổ như vậy.

## Chạy một lệnh

*Tệp > Chạy lệnh OS* hỏi một lệnh trên một dòng dùng chung lịch sử với dòng lệnh.

- *Trong cửa sổ* chạy lệnh trong cửa sổ riêng, không phải trong bảng điều khiển.
- *Phóng to* mở cửa sổ đó phủ toàn bộ màn hình nền.
- *Modal* giữ bàn phím trong cửa sổ đó cho đến khi nó được đóng.

## Lịch sử lệnh

`Alt+F8`, hoặc *Tiện ích > Lịch sử lệnh*, liệt kê các lệnh bạn đã gõ, lệnh mới nhất ở cuối.

![Hộp thoại Lịch sử lệnh: sáu lệnh, lệnh đầu tiên được đánh dấu là giữ lại, cùng các nút Chạy, Bỏ, Sửa, Xóa và Hủy](shots/command-history.svg)

- *Chạy*, hoặc `Enter`, chạy lệnh dưới con trỏ.
- *Bỏ* đưa lệnh vào dòng lệnh mà không chạy.
- *Sửa* thay đổi lệnh trong một hộp thoại; lệnh đã sửa trở thành lệnh mới nhất.
- *Xóa*, hoặc `Del`, gỡ lệnh khỏi lịch sử.

Gõ trên danh sách sẽ đi vào dòng *Lọc* phía trên nó, và danh sách chỉ hiển thị các lệnh có chứa đoạn văn bản đó, không phân biệt hoa thường; `Esc` xóa dòng lọc, và nút *X* bên cạnh cũng vậy.

*Tiện ích > Tìm lịch sử mờ*, `Alt+Shift+F8`, tìm trong các lệnh đã gõ ở đây và trong shell bằng `fzf`.

## Lịch sử tệp

`Alt+PgDn` liệt kê các tệp đã xem trước đó và `Alt+PgUp` các tệp đã sửa trước đó; chúng là *Lịch sử xem tệp* và
*Lịch sử sửa tệp* trong menu *Tiện ích*. *Mở* mở lại tệp dưới con trỏ, và *Xóa mục* gỡ tệp khỏi danh sách.
