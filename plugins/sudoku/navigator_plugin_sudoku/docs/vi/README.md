# Sudoku

Hãy điền vào lưới sao cho mỗi hàng, mỗi cột và mỗi khối 3 × 3 đều chứa các chữ số từ 1 đến 9, mỗi số đúng một lần.
Hãy chọn `≡ > Trò chơi > Sudoku`. Mỗi câu đố được tạo mới và có đúng một lời giải.

## Cách chơi

| Phím | Chức năng |
|---|---|
| Các phím mũi tên | Di chuyển con trỏ (vượt qua một cạnh thì vòng sang phía bên kia) |
| `1`–`9` | Nhập chữ số; nhập lại cùng chữ số đó thì xóa nó |
| `Del`, `Backspace`, `0` | Xóa ô |
| `Ins`, `P` | Bật hoặc tắt chế độ Bút chì: khi đó chữ số được ghi thành ghi chú |
| `Alt+1`–`Alt+9` | Một ghi chú, ở chế độ nào cũng được |
| `F3` | Một gợi ý |
| `F6` | Kiểm tra |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Hoàn tác / Làm lại |
| `F2` | Câu đố mới |
| `F4` | Kỷ lục |
| `F5` | Thiết lập |
| `Esc` | Đóng cửa sổ |

Nhấp chuột chọn một ô. Các chữ số có sẵn của câu đố được in đậm và không thể thay đổi. Chữ số trùng với một chữ số
khác trong hàng, cột hoặc khối của nó được hiển thị màu đỏ, và mọi ô chứa chữ số tại con trỏ đều được đánh dấu.

**Ghi chú**: các chữ số nhỏ trong một ô (hiển thị tối đa ba số; dòng bên dưới lưới liệt kê toàn bộ ghi chú của ô
tại con trỏ). Nhập một chữ số sẽ xóa chữ số đó khỏi các ghi chú xung quanh.

**Gợi ý** điền một ô và cho biết lý do: đó là chữ số duy nhất hợp với ô, hoặc là chỗ duy nhất còn lại cho một chữ số
trong hàng, cột hoặc khối của nó. **Kiểm tra** đánh dấu các ô nhập sai cho đến nước đi tiếp theo của bạn.

## Quay lại một câu đố

Nếu bạn đóng cửa sổ hoặc thoát Navigator khi câu đố chưa xong, lần sau mở Sudoku nó sẽ trở lại đúng như lúc bạn để
lại (cả ghi chú, thời gian và mọi thứ). Còn `F2` thì bắt đầu một câu đố mới thay thế.

## Kỷ lục

Mười thời gian tốt nhất được lưu cho mỗi độ khó. Câu đố được giải nhờ gợi ý thì không được xếp hạng.

## Thiết lập

| Độ khó | Cần gì để giải |
|---|---|
| Dễ | Chỉ những ô mà duy nhất một chữ số hợp; cho sẵn ít nhất 36 chữ số |
| Trung bình | Thêm cả những chữ số chỉ còn một chỗ trong hàng, cột hoặc khối |
| Khó | Hơn thế nữa: cặp, chuỗi, hoặc thử một chữ số |

OK tạo một câu đố mới. Giá trị này được lưu trong `navigator.ini` dưới dạng `difficulty` trong `[plugin_sudoku]`.
