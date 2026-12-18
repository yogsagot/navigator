# Công cụ PDF

Công cụ PDF làm việc trên các tệp PDF được chọn trong bảng: các tệp đã đánh dấu, hoặc tệp dưới con trỏ. Chúng nằm
trong `Tiện ích > Các plugin > Công cụ PDF`; *Xoay trang* và *Trích trang* cũng có trong menu chuột phải của một PDF
(dưới *Plugin*).

Mỗi tệp mới được đặt cạnh tệp gốc, trong cùng thư mục, và một tệp đã có không bao giờ bị ghi đè: một tên đã được dùng
sẽ được thêm số, như `merged (2).pdf`. Ngoại lệ duy nhất là *Xoay trang* với *Thay bản gốc*. Một tệp được ghi trọn
vẹn hoặc không ghi gì cả, và một thao tác dài hiển thị tiến độ của nó và có thể dừng lại.

## Gộp

`Gộp...` đặt các trang của các PDF đã chọn (hai hoặc nhiều hơn) nối tiếp nhau vào một tệp mới. Hộp thoại liệt kê
chúng theo thứ tự mà các trang của chúng sẽ nối tiếp: di chuyển một tệp bằng *Chuyển lên* và *Chuyển xuống*, và đặt
tên cho tệp mới (ban đầu là `merged.pdf`).

## Tách thành trang

Mỗi trang của mỗi PDF đã chọn trở thành một tệp riêng: `report.pdf` cho ra `report-001.pdf`, `report-002.pdf`, v.v.

## Trích trang

Hỏi những trang nào, rồi ghi chúng, theo thứ tự đã viết, vào một tệp mới đặt tên theo chúng: `report-p1-3,5.pdf`.
Các trang được viết như trong hộp thoại in: `1-3, 5, 8-` là các trang 1 đến 3, trang 5, và từ trang 8 đến hết; `3,1`
đặt trang 3 trước trang 1.

## Xoay trang

Hỏi những trang nào (ban đầu là tất cả) và theo hướng nào: 90 độ theo chiều kim đồng hồ, 180 độ, hoặc 90 độ ngược
chiều kim đồng hồ. Kết quả được ghi vào `report-rotated.pdf`, hoặc, với *Thay bản gốc*, ghi đè lên chính tệp đó.

## Mã hóa và giải mã

`Mã hóa...` hỏi mật khẩu hai lần và ghi `report-encrypted.pdf`, tệp này sẽ hỏi mật khẩu đó khi được mở. Nó dùng
AES-256 khi gói Python `cryptography` được cài đặt; không có gói đó, RC4 yếu hơn được dùng và bạn sẽ được thông báo.

`Giải mã...` hỏi mật khẩu của các PDF đã mã hóa được chọn và ghi `report-decrypted.pdf` không có mật khẩu.

Một PDF cần mật khẩu thì không thể gộp, tách, trích trang hoặc xoay: hãy giải mã nó trước.
