# SMB (chia sẻ Windows)

Plugin SMB mở các tệp của một thư mục chia sẻ Windows hoặc Samba trong một bảng: duyệt chúng, xem và sửa tệp, và sao
chép chúng vào và ra bằng `F5`. Nó cần gói Python `smbprotocol`, gói này được cài kèm khi cài plugin.

## Mở một thư mục chia sẻ

`Tiện ích > Liên kết > SMB (chia sẻ Windows)...` (hoặc *SMB* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở một
trình quản lý liên kết giống như của các giao thức khác (trang *Kết nối* trong Trợ giúp). Tên đầu tiên trên dòng
*Chia sẻ/thư mục* là thư mục chia sẻ, phần theo sau là một thư mục bên trong nó: `public/docs`. Để trống thì bảng liệt
kê các thư mục chia sẻ của máy chủ.

Mật khẩu được hỏi khi máy chủ cần, và có thể được lưu trong keyring của desktop. Khi không có *Đăng nhập*, Navigator
kết nối với tư cách khách, hoặc bằng vé Kerberos mà bạn đã có.

Từ dòng lệnh: `nav smb://user@server/share/dir`.

## Những gì hoạt động

Liệt kê, xem, sửa, sao chép vào và ra, tạo thư mục, đổi tên và xóa đều hoạt động như trên đĩa. Quyền của Windows
không được hiển thị hay thay đổi.
