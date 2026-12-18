# rclone

Plugin rclone mở trong một bảng bất kỳ remote nào mà `rclone` biết -- Google Drive, OneDrive, Dropbox, Box, pCloud,
Mega, Backblaze B2, một máy chủ WebDAV và khoảng bảy mươi dịch vụ khác: duyệt chúng, xem và sửa tệp, và sao chép
chúng vào và ra bằng `F5`. Nó cần lệnh `rclone`; thiếu lệnh này thì mục của nó bị làm mờ.

## Mở một remote

`Tiện ích > Liên kết > Remote rclone...` (hoặc *Remote rclone* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở một
trình quản lý liên kết giống như của các giao thức khác (trang *Kết nối* trong Trợ giúp). Bên dưới các liên kết đã
lưu của bạn, nó liệt kê mọi remote mà `rclone config` đã thiết lập, kèm loại của từng remote; chọn một remote và
nhấn *Kết nối*. `Ctrl+R` đọc lại danh sách.

- *Remote* là tên của remote, đúng như `rclone config` đã đặt.
- *Thư mục* là nơi bảng bắt đầu; để trống là thư mục gốc của remote.
- *Cấu hình...* chạy `rclone config` trong một cửa sổ, để thiết lập, thay đổi hoặc xóa các remote.

Một cấu hình rclone được giữ ở dạng mã hóa sẽ hỏi mật khẩu của nó một lần, và mật khẩu có thể được lưu trong keyring
của desktop.

Từ dòng lệnh: `nav rclone://REMOTE/dir`.

## Những gì hoạt động

Liệt kê, xem, sửa, sao chép vào và ra, tạo thư mục, đổi tên và xóa đều hoạt động như trên đĩa, trong phạm vi dịch vụ
cho phép: với một remote không thể đổi tên thư mục, thư mục được sao chép rồi bản gốc bị xóa.
