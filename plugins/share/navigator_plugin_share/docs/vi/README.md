# Chia sẻ web

Plugin chia sẻ web gửi tệp tới điện thoại, máy tính bảng hoặc máy tính khác trong cùng mạng mà không cần cáp, đám mây hay ứng dụng: Navigator cung cấp các tệp trên một trang web tạm thời, và thiết bị kia mở trang đó bằng cách quét mã QR.

## Chia sẻ

Chọn tệp (và thư mục) rồi chọn `Tiện ích > Các plugin > Chia sẻ web...`, hoặc *Chia sẻ trên mạng...* trong menu chuột phải (dưới *Plugin*). Một cửa sổ mở ra với:

- mã QR: quét nó bằng camera của điện thoại để mở trang;
- địa chỉ, để gõ vào trình duyệt của máy tính khác (*Sao chép địa chỉ* đưa nó vào bộ nhớ tạm);
- số lần các mục đã được tải xuống, trên tiêu đề và cạnh địa chỉ.

Trang liệt kê những gì được chia sẻ: mỗi tệp để tải xuống, mỗi thư mục dưới dạng một tệp zip chứa nội dung của nó, và khi có nhiều hơn một mục thì tất cả trong một tệp zip. Đóng cửa sổ, hoặc nhấn *Dừng chia sẻ*, để kết thúc chia sẻ; việc chia sẻ cũng kết thúc khi Navigator thoát. Bạn có thể tiếp tục làm việc trong Navigator trong khi nó chia sẻ.

## Những điều cần biết về an toàn

- Địa chỉ chứa một mã ngẫu nhiên. Thiết bị không có mã đó — hoặc có mã sai — nhận được *not found*, và không bao giờ có gì khác được cung cấp: chỉ những gì bạn đã chọn, không bao giờ là các tệp khác của máy tính. Một liên kết bên trong thư mục được chia sẻ mà dẫn ra ngoài thư mục đó sẽ bị bỏ khỏi tệp zip của nó.
- Việc chia sẻ chỉ diễn ra trong mạng cục bộ, và chỉ kéo dài khi cửa sổ của nó còn mở.
- Trang dùng HTTP thường, không phải HTTPS: bất kỳ ai trong cùng mạng nhìn thấy địa chỉ đều có thể lấy các tệp. Hãy dùng nó trên mạng bạn tin cậy (ở nhà, không phải Wi-Fi của quán cà phê).
- Tường lửa trên máy tính này có thể chặn các thiết bị khác: hãy cho phép cổng hiển thị trong địa chỉ, hoặc đặt một cổng cố định (xem bên dưới) và cho phép cổng đó.

## Nhận tệp

Khi bật `allow_upload`, trang còn có *Send files here* (Gửi tệp đến đây): các tệp gửi từ điện thoại được đặt vào thư mục của bảng với tên riêng của chúng (được đánh số nếu tên đã có), mỗi tệp không lớn hơn giới hạn. Ban đầu tắt.

## Cài đặt

Trong `navigator.ini`, dưới `[plugin_share]`:

| Cài đặt | Tác dụng |
|---|---|
| `allow_upload` | Trang nhận các tệp được gửi tới nó (ban đầu tắt) |
| `max_upload_mib` | Tệp lớn nhất có thể gửi, tính bằng MiB (2048) |
| `address` | Địa chỉ để chia sẻ; để trống là địa chỉ của máy tính này trong mạng cục bộ |
| `port` | Cổng; 0 (ban đầu) là một cổng trống bất kỳ |

Mã QR cần gói Python `segno`; không có nó, cửa sổ chỉ hiển thị địa chỉ.
