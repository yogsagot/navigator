# Tiện ích

## Danh sách tiến trình

*Tiện ích > Danh sách tiến trình* hiển thị các tiến trình đang chạy.

![Cửa sổ Danh sách tiến trình: tám tiến trình cùng người dùng, trạng thái, tỷ lệ CPU, bộ nhớ và lệnh của chúng](shots/process-list.svg)

| Phím | Chức năng |
|---|---|
| Gõ phím, `F4` | Lọc danh sách, chỉ giữ các tiến trình có lệnh, tên, người dùng hoặc số chứa đoạn văn bản; `Esc` xóa bộ lọc |
| `Ctrl+T` | Hiển thị các tiến trình dưới dạng cây cha và con |
| `Ctrl+H` | Chỉ hiển thị các tiến trình của riêng bạn |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Sắp xếp theo số, người dùng, trạng thái, tải CPU, bộ nhớ, lệnh |
| `Left`, `Right` | Cuộn các lệnh dài |
| `F3` | Hiển thị chi tiết của một tiến trình |
| `F7` | Gửi một tín hiệu bạn chọn |
| `F8`, `Del` | Kết thúc tiến trình, sau khi hỏi |
| `Ctrl+R` | Đọc lại danh sách |

Nhấp chuột vào tiêu đề của một cột sẽ sắp xếp theo cột đó. Khi một tín hiệu bị từ chối vì thiếu quyền, bạn được đề
nghị gửi nó với quyền root.

## Dịch vụ

*Tiện ích > Dịch vụ* liệt kê các dịch vụ của hệ thống và điều khiển chúng, thông qua systemd, OpenRC, runit hoặc
SysVinit.

![Cửa sổ Dịch vụ: bảy unit cùng trạng thái của chúng và việc chúng có khởi động cùng hệ thống hay không](shots/services.svg)

| Phím | Chức năng |
|---|---|
| `Enter` | Hiển thị chi tiết của một dịch vụ |
| `F3` | Hiển thị nhật ký của nó, và theo dõi nhật ký |
| `F4` | Sửa cấu hình của nó |
| `F5`, `F6`, `F7` | Khởi động, khởi động lại, nạp lại |
| `F8`, `Del` | Dừng, sau khi hỏi |
| `Ctrl+E`, `Ctrl+D` | Bật và tắt việc khởi động cùng hệ thống |
| `Ctrl+U` | Hiển thị các dịch vụ của riêng bạn |
| `Ctrl+A` | Hiển thị unit thuộc mọi loại |
| `Ctrl+S` | Lọc danh sách |
| `Ctrl+R` | Đọc lại danh sách |

Thay đổi một dịch vụ hệ thống thường cần quyền root, và bạn sẽ được đề nghị dùng quyền đó.

## Giám sát hệ thống

*Tiện ích > Giám sát hệ thống* hiển thị tải trên từng bộ xử lý, bộ nhớ và swap đang dùng, cùng nhiệt độ và tốc độ
quạt mà máy báo cáo.

![Cửa sổ Giám sát hệ thống: một thanh cho mỗi bộ xử lý, bộ nhớ và swap, cùng hai nhiệt độ](shots/system-monitor.svg)

## Sửa môi trường

*Tiện ích > Sửa môi trường* hiển thị các biến môi trường được truyền cho những chương trình khởi chạy từ Navigator,
và cho phép bạn thay đổi chúng.

![Trình sửa biến môi trường: các biến trong một danh sách và giá trị của biến dưới con trỏ](shots/environment.svg)

- *Biến* liệt kê các tên. Giá trị của biến dưới con trỏ nằm trên dòng *Giá trị*, nơi bạn có thể sửa nó.
- *Đổi tên* đặt cho biến một tên khác.
- *Nối thêm* thêm một biến mới.
- *Xóa* gỡ bỏ biến dưới con trỏ.
- *OK* giữ các thay đổi; *Hủy* bỏ tất cả.

Các thay đổi có hiệu lực với những chương trình Navigator khởi chạy từ lúc đó trở đi: trình xem và trình soạn thảo
bên ngoài, các lệnh của menu người dùng, và shell trong bảng điều khiển. Chúng tồn tại cho đến khi bạn thoát
Navigator.

## Thông tin hệ thống

*Tiện ích > Thông tin hệ thống* cho biết máy là gì: *Bo mạch chủ* và bộ xử lý, *Ổ đĩa*, *Bộ nhớ*, và trong mục
*Khác* là hệ thống, nhân (kernel), tên máy và thời gian máy đã chạy.

![Hộp thoại Thông tin hệ thống: bo mạch chủ, các ổ đĩa, bộ nhớ và hệ thống](shots/system-information.svg)

## Lịch

*Tiện ích > Lịch* hiển thị một tháng, với ngày hôm nay được đánh dấu. Bên dưới các tuần, ngày dưới con trỏ được
viết đầy đủ theo định dạng ngày của phần cài đặt [Quốc gia](settings.md#quốc-gia).

![Cửa sổ Lịch hiển thị tháng 1 năm 2026](shots/calendar.svg)

| Phím | Chức năng |
|---|---|
| Phím mũi tên | Di chuyển từ ngày này sang ngày khác |
| `PgUp`, `PgDn` | Tháng trước và tháng sau |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Năm trước và năm sau |
| `M`, `Y` | Chọn một tháng, hoặc một năm, từ danh sách |
| `T` | Đến ngày hôm nay; cũng là nút *Đến ngày hôm nay* |
| `C` | Chuyển qua lại giữa lịch kia và lịch Gregory |
| `Esc` | Đóng lịch |

Menu *Lịch* có cùng các lệnh này và thêm hai lệnh nữa. *Hệ lịch* hiển thị tháng theo một lịch khác, chẳng hạn lịch
Do Thái, lịch Hồi giáo hoặc lịch Ba Tư. *Kiểu xem lịch* cho biết phần nào của lịch đó được hiển thị bên cạnh tháng
Gregory: chỉ tháng của nó, ngày viết đầy đủ theo lịch đó bên dưới tháng Gregory, tháng của nó với ngày Gregory viết
đầy đủ bên dưới, hoặc hai tháng đặt cạnh nhau.

## Bảng ký tự

`Ctrl+B`, hoặc *Tiện ích > Bảng ký tự*, tìm một ký tự và gõ nó vào vị trí của con trỏ.

![Hộp thoại Bảng ký tự: các khối ở bên trái, các ký tự của Basic Latin, cùng tên và mã của ký tự được chọn](shots/character-table.svg)

- *Tìm* tìm ký tự theo tên, chẳng hạn `arrow` hoặc `euro`.
- Danh sách bên trái chọn một nhóm ký tự, và dòng bên dưới nó thu hẹp các nhóm theo tên.
- Lưới bên phải hiển thị nhóm. Ký tự dưới con trỏ được mô tả ở dưới cùng.
- *Chèn* gõ ký tự đó, còn *Sao chép* đưa nó vào bộ nhớ tạm (clipboard).

Trên terminal được đặt chỉ dùng ký tự ASCII thuần, bảng này là *Bảng ASCII* của DOS Navigator: 256 ký tự, cùng mã
của ký tự dưới con trỏ ở dạng thập phân và hex.

## SmartPad

`Alt+Q`, hoặc *SmartPad* trong menu `≡`, mở một sổ ghi chép được giữ lại từ phiên này sang phiên sau. Mỗi lần mở,
nó thêm một dòng ghi ngày và giờ ở cuối và đặt con trỏ bên dưới, để sổ đọc giống như một nhật ký. Đây là một cửa
sổ [trình soạn thảo](editor.md), và nó tự lưu khi bạn đóng.

## Menu hệ thống

Menu `≡`, ở đầu bên trái của thanh menu, chứa những gì thuộc về Navigator nói chung.

| Mục | Chức năng |
|---|---|
| *Giới thiệu* | Hiển thị phiên bản, giấy phép và tác giả |
| *Bảng lệnh* | Tìm bất kỳ [lệnh](windows.md#bảng-lệnh) nào qua vài chữ cái của nó |
| *Làm mới màn hình* | Vẽ lại toàn bộ màn hình, đè lên những gì chương trình khác để lại |
| *Nghỉ màn hình* | Bật trình bảo vệ màn hình ngay lập tức |
| *Chụp màn hình*, `Shift+Alt+Ins` | Sao chép một vùng chữ nhật của màn hình vào bộ nhớ tạm (clipboard) |
| *Màn hình người dùng*, `Alt+F5` | Hiển thị [bảng điều khiển](console.md#bảng-điều-khiển) cho đến khi một phím được nhấn |
| *Cửa sổ output*, `Ctrl+O` | Cất các cửa sổ đi để gõ trong bảng điều khiển, và đưa chúng trở lại |
| *SmartPad*, `Alt+Q` | Mở [sổ ghi chép](#smartpad) |
| *Thùng rác bật/tắt* | Hiển thị hoặc ẩn thùng rác mà tệp được thả vào để xóa |
| *Trò chơi > Tetris và Pentix*, `Alt+F9` | Mở [trò chơi](game.md) |

`Alt+X` thoát Navigator. Navigator hỏi trước; *Không hỏi lại* trong câu hỏi, hoặc *Xác nhận thoát* trên trang
[Xác nhận](settings.md#xác-nhận), tắt câu hỏi này.
