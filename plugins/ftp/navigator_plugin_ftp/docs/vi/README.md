# FTP

Plugin FTP mở các tệp của một máy chủ FTP hoặc FTPS trong một bảng: duyệt chúng, xem và sửa tệp, và sao chép chúng
vào và ra bằng `F5`. Nó không cần cài thêm gì: FTP là một phần của Python.

## Mở một máy chủ

`Tiện ích > Liên kết > FTP...` (hoặc *FTP* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở một trình quản lý liên
kết giống như của các giao thức khác (trang *Kết nối* trong Trợ giúp), với thêm một dòng:

- *Mã hóa bằng TLS (FTPS)*: khi được đánh dấu, phiên và dữ liệu đi qua TLS (`ftps://`); khi không đánh dấu, là FTP
  thường (`ftp://`). Một liên kết mới bắt đầu ở trạng thái không đánh dấu.

Để trống *Đăng nhập* thì sẽ đăng nhập ẩn danh (anonymous). Mật khẩu được hỏi khi máy chủ cần, và có thể được lưu
trong keyring của desktop.

Từ dòng lệnh: `nav ftp://user@host/dir`, hoặc `nav ftps://host/`.

## Những gì hoạt động

Liệt kê, xem, sửa, sao chép vào và ra, tạo thư mục, đổi tên, xóa và thay đổi quyền đều hoạt động như trên đĩa. Một
máy chủ liệt kê tệp bằng `MLSD` cho biết thời gian chính xác của chúng; `LIST` của một máy chủ cũ hơn được đọc tốt
nhất có thể. Một kết nối bị máy chủ cắt sẽ được tạo lại.
