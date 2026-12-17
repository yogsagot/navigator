# Container và Android

Plugin Container và Android mở trong một bảng các tệp bên trong một container Docker hoặc Podman đang chạy, hoặc trên
một điện thoại hay máy tính bảng Android: duyệt, xem và sửa chúng, và sao chép tệp vào và ra bằng `F5`. Nó cũng mở
một shell ở đó. Mỗi bước đều chạy một lệnh: `docker exec`, `podman exec` hoặc `adb shell`, nên lệnh đó phải được
cài đặt. Một mục thiếu lệnh sẽ bị tô xám, và chú thích của nó cho biết cần cài gì.

## Mở một container hoặc một thiết bị

`Tiện ích > Liên kết > Container Docker...`, *Container Podman...* hoặc *Thiết bị Android (adb)...* (cũng có dưới
*Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở một trình quản lý liên kết giống như của các giao thức khác. Bên dưới các
liên kết đã lưu của bạn, nó liệt kê những gì đang có lúc này: các container đang chạy cùng image của chúng, hoặc các
thiết bị đang gắn cùng model của chúng. Chọn một mục rồi nhấn *Kết nối*. `Ctrl+R` đọc lại danh sách, còn *Mới* giữ
mục đã chọn thành một liên kết đã lưu.

| Dòng | Nó là gì |
|---|---|
| *Container* | Tên hoặc ID của container |
| *Người dùng* | Chạy với tư cách ai bên trong container (`exec -u`). Để trống là người dùng riêng của container |
| *Số sê-ri* | Số serial của thiết bị, như `adb devices` liệt kê. Một thiết bị trên mạng còn có cả cổng |
| *Thư mục* | Nơi bảng bắt đầu. Để trống là thư mục làm việc của container, hoặc `/sdcard` trên thiết bị |

Từ dòng lệnh: `nav docker://web/srv`, `nav podman://box/` hoặc `nav adb://R58M123ABC/sdcard/DCIM`.

Thiết bị phải bật gỡ lỗi USB và cho phép máy tính này. Một thiết bị chưa cho phép sẽ được liệt kê là *unauthorized*;
hãy cho phép trên thiết bị rồi thử lại.

## Những gì hoạt động

Xem, sửa, sao chép vào và ra, tạo thư mục, đổi tên, xóa, thuộc tính và liên kết đều hoạt động, như trên một máy chủ.
Một container cần có shell (`sh`) và các công cụ thông thường (`ls`, `stat`, `cat`) để đọc được tệp của nó; một
container được dựng mà không có chúng thì không thể mở, và Navigator sẽ báo điều đó. Một container dừng lại trong lúc
đang được hiển thị sẽ đóng kết nối, và bảng quay về đĩa.

## Một shell ở đó

`Tiện ích > Shell từ xa > Container Docker...`, *Container Podman...* hoặc *Thiết bị Android (adb)...* chọn một nơi
trong cùng trình quản lý liên kết đó và mở một shell ở đó trong một cửa sổ: `docker exec -it` với shell đăng nhập của
người dùng, hoặc `adb shell`, trong thư mục đã chọn. Cửa sổ đóng lại khi shell kết thúc, và vẫn mở khi chính lệnh đó
thất bại, để bạn có thể đọc lý do.
