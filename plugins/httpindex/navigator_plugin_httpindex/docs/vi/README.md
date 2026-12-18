# Các thư mục HTTP

Plugin Các thư mục HTTP mở danh sách thư mục của một máy chủ web trong một bảng: những trang mà Apache, nginx,
lighttpd, Caddy hoặc `python -m http.server` tạo ra cho một thư mục, chẳng hạn bản sao (mirror) của một bản phân phối,
các tệp tải về của một máy chủ build hay thư mục chia sẻ của một đồng nghiệp. Các tệp của chúng được liệt kê như tệp
của một thư mục. `F3` xem một tệp, `F5` sao chép tệp ra bảng kia, và `Enter` đi vào một thư mục.

## Mở một thư mục

- `Tiện ích > Liên kết > Thư mục HTTP...`, hoặc *Thư mục HTTP...* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`: gõ
  địa chỉ, chẳng hạn `https://mirror.example.org/pub/`.
- Trên dòng lệnh khi khởi động: `nav https://mirror.example.org/pub/`.

`Alt+H` (Ngắt kết nối) đóng nó, như với mọi liên kết.

## Những gì được hiển thị

Tên lấy từ các liên kết của trang: mỗi liên kết tới một thứ trong thư mục đó là một mục, và mục kết thúc bằng `/` là
một thư mục. Các liên kết tới nơi khác, các liên kết sắp xếp của trang và thư mục cha của nó bị bỏ qua. Thời gian và
kích thước là những gì trang hiển thị. Nhiều máy chủ làm tròn kích thước (`12K`), nên kích thước trong bảng có thể chỉ
là gần đúng; kích thước dùng khi xem hoặc sao chép là kích thước chính xác của máy chủ.

`F3` đọc một tệp lớn từng phần khi máy chủ cho phép, nên một tệp lớn mở ra ngay. Nếu không, tệp được tải về toàn bộ
trước. Không thể ghi gì cả: sao chép vào bảng, xóa, đổi tên và tạo thư mục đều bị làm mờ.

## Mật khẩu

Một máy chủ yêu cầu mật khẩu cần có tên đăng nhập trong địa chỉ: `https://ann@files.example.org/private/`. Khi đó
Navigator hỏi mật khẩu, và *Lưu vào keyring* giữ nó trong keyring của desktop. Mật khẩu chỉ được gửi tới máy chủ đó,
và không được chuyển tiếp tới nơi mà máy chủ chuyển hướng.

Hãy ưu tiên địa chỉ `https://` cho mọi thứ cần mật khẩu: qua `http://` mật khẩu được truyền đi không mã hóa.
