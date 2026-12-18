# Reversi

Trò chơi cờ bàn cho hai bên, Đen và Trắng. Hãy chơi với máy tính, hoặc với một người khác trên cùng bàn phím. Hãy
chọn `≡ > Trò chơi > Reversi`.

## Luật chơi

Mỗi nước đi đặt một quân cờ màu của bạn vào một ô trống sao cho nó kẹp một hàng thẳng (ngang, dọc hoặc chéo) gồm các
quân của bên kia giữa nó và một quân khác của bạn. Mọi quân bị kẹp đều được lật sang màu của bạn. Đen đi trước. Bên
không có nước đi thì bỏ lượt; khi cả hai bên đều không đi được, ván cờ kết thúc và bên có nhiều quân hơn thắng.

## Cách chơi

Những ô bạn có thể đi được đánh dấu bằng một chấm nhỏ.

| Phím | Chức năng |
|---|---|
| Các phím mũi tên | Di chuyển con trỏ |
| `Enter`, `Space` | Đi vào ô tại con trỏ |
| `Ctrl+Z`, `Alt+Backspace` | Hoàn tác: khi chơi với máy tính, lùi về nước đi gần nhất của bạn |
| `F2` | Ván mới |
| `F4` | Thành tích của bạn khi đấu với máy |
| `F5` | Thiết lập |
| `Esc` | Đóng cửa sổ |

Nhấp vào một ô sẽ đi vào ô đó. Số quân của mỗi bên được đếm phía trên bàn cờ. Bên dưới bàn cờ, cửa sổ cho biết đến
lượt ai, máy tính vừa đi vào ô nào, khi nào một bên bỏ lượt, và ai thắng. Nước đi gần nhất của máy tính được hiển thị
trên nền màu khác.

## Kỷ lục

Các ván bạn thắng, thua và hòa khi đấu với máy tính được lưu riêng cho từng mức sức mạnh.

## Thiết lập

| Lựa chọn | Chức năng |
|---|---|
| Đối thủ | Máy tính, hoặc Người khác (hai người lần lượt dùng bàn phím) |
| Sức mạnh | Dễ (tính trước một nước, và không phải lúc nào cũng đúng), Thường (ba nước), Mạnh (nghĩ tới một giây mỗi nước, tính trước xa nhất có thể) |
| Bạn cầm | Đen, bên đi trước, hoặc Trắng |

OK bắt đầu một ván mới. Các giá trị này được lưu trong `navigator.ini` trong `[plugin_reversi]`.
