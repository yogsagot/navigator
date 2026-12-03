# Hộp thoại

Hộp thoại giữ bàn phím cho đến khi bạn đóng nó.

## Phím trong hộp thoại

| Phím | Tác dụng |
|---|---|
| `Tab`, `Shift+Tab` | Đến điều khiển tiếp theo hoặc trước đó |
| `Alt` và một chữ cái được tô sáng | Đến điều khiển có chữ cái đó |
| `Enter` | Nhấn nút mặc định, nút được đánh dấu bằng các mũi tên |
| `Esc` | Đóng hộp thoại mà không làm gì |
| `Space` | Đánh dấu chọn một hộp kiểm, hoặc chọn một nút chọn |
| `Down` trên một dòng có `↓` bên cạnh | Mở lịch sử của dòng đó |
| `F1` | Hiện trợ giúp cho hộp thoại này |

Trong danh sách lịch sử, `Enter` lấy một mục và `Del` quên nó đi.

## Chọn một tệp

Nhiều lệnh hỏi một tệp bằng cùng một hộp thoại: tên trên một dòng, và bên dưới là các tệp và thư mục của nơi đang
được xem.

![Hộp thoại Mở tệp: một dòng cho tên, các thư mục ở bên trái và các tệp ở bên phải](shots/file-dialog.svg)

- *Tên* là tên của tệp. Bạn có thể gõ cả một đường dẫn. Tên có `*` hoặc `?`, hoặc tên của một thư mục, sẽ liệt kê
  các tệp đó thay vì chọn một tệp.
- *Tệp* liệt kê các tệp khớp. Gõ chữ cái ở đó sẽ tìm một tên bắt đầu bằng chúng.
- *Thư mục* liệt kê các thư mục; `Enter` trên một thư mục sẽ đi vào nó.
- Khung ở phía dưới hiển thị đường dẫn, cùng kích thước và ngày của tệp dưới con trỏ.
- *OK*, hoặc `Enter` trên một tệp, chọn tệp đó.

`Left` và `Right` di chuyển giữa các danh sách và các nút.
