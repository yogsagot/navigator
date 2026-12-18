# Thư

Plugin mail mở các tệp thư theo cách Navigator mở một tệp zip: `Enter` trên một tệp `.eml` (một thư) hoặc `.mbox`
(một hộp thư gồm nhiều thư) sẽ đi vào bên trong. Xem nội dung bằng `F3`, và sao chép tệp đính kèm sang bảng kia bằng
`F5`. Không thể thay đổi gì ở bên trong.

## Bên trong có gì

Một tệp `.mbox` chứa một thư mục cho mỗi thư, được đánh số theo thứ tự các thư trong tệp, kèm ngày và tiêu đề:
`12 2026-12-01 Hóa đơn tháng Mười một`. Một tệp `.eml` chứa trực tiếp các tệp đó.

| Tệp | Đó là gì |
|---|---|
| `message.txt` | Người gửi và người nhận, ngày và tiêu đề, rồi đến nội dung thư |
| `message.html` | Phiên bản HTML của thư, nếu có (`F3` hiển thị nó đã được bố cục) |
| `message.eml` | Thư đúng như trong tệp, kể cả các phần đầu thư |
| Mỗi tệp đính kèm | Mang tên riêng của nó. Hai tệp đính kèm trùng tên được đánh số (`data (2).csv`); tệp không có tên được gọi là `attachment-N` |
| Một thư được chuyển tiếp | Dưới dạng `Subject.eml`, mà `Enter` lại có thể đi vào |

## Các tệp thư khác

Một tệp thư không có một trong các phần mở rộng này -- `Inbox` của Thunderbird, một tệp đơn lẻ của Maildir -- được mở
bằng `Ctrl+PgDn` (`Tệp > Tệp nén > Mở tệp nén`) trên nó.

Một hộp thư lớn được đọc một lần khi mở, dưới một hộp mà `Esc` có thể dừng.

## Cài đặt

`[plugin_mail] enter_opens_mail` trong `navigator.ini` (ban đầu bật): khi tắt, `Enter` trên một tệp `.eml` hoặc
`.mbox` sẽ mở nó như mọi tệp khác, trong chương trình thư của bạn; `Ctrl+PgDn` vẫn đi vào bên trong. Thay đổi có hiệu
lực từ lần khởi động tiếp theo.
