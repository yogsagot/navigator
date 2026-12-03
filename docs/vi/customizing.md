# Phím và màu sắc

## Phím tắt

*Tùy chọn > Cấu hình > Phím tắt* thay đổi phím nào làm gì. Các phím được liệt kê theo từng mục, mỗi mục cho một nơi
chúng hoạt động: mọi nơi, trình quản lý tệp, trình soạn thảo, trình xem, hộp thoại, v.v.

![Hộp thoại Phím tắt: các mục ở bên trái, các lệnh của một mục cùng phím của chúng, và các nút ở bên phải](shots/key-bindings.svg)

Chọn một lệnh và nhấn phím bạn muốn gán cho nó.

*Lưu* ghi toàn bộ bộ phím vào một tệp, và *Nạp* đọc một bộ. Navigator đi kèm bốn bộ: bộ mặc định của nó, và các bộ
theo WordStar, DOS Navigator 1.51 và Emacs.

Các phím tắt được giữ trong `keybindings.ini` trong thư mục cấu hình. Các phím di chuyển con trỏ trong danh sách và
trong văn bản là cố định.

## Màu sắc

*Tùy chọn > Màu sắc* thay đổi màu của chủ đề đang dùng.

![Hộp thoại Màu sắc: nhóm Panel tệp được chọn, các mục của nó, màu chữ và màu nền, các thuộc tính và một mẫu văn bản](shots/colors.svg)

- *Nhóm* và *Mục* chọn thứ cần tô màu.
- *Màu chữ* và *Màu nền* chọn từ mười sáu màu; các dòng bên cạnh nhận bất kỳ màu nào, dưới dạng tên hoặc dạng
  `#rrggbb`.
- Năm hộp kiểm đặt đậm, mờ, nghiêng, gạch chân và đảo màu. Hộp hiển thị `?` để nguyên thuộc tính như mục đó thừa
  hưởng.

Màn hình thay đổi theo khi bạn chỉnh sửa. *OK* giữ các thay đổi cho chủ đề này; *Hủy* đưa mọi thứ trở lại như cũ.

*Lưu bảng màu* lưu các màu thành một chủ đề của riêng bạn, mà `--theme` và *Nạp bảng màu* sau đó sẽ tìm thấy. *Nạp
bảng màu* lấy màu của một chủ đề khác.

Để dùng một chủ đề khác, hãy khởi động Navigator với `--theme NAME`; `--list-themes` liệt kê tên các chủ đề.
