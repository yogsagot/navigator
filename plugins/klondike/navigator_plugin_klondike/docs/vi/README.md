# Xếp bài Klondike

Trò xếp bài một người chơi. Hãy chọn `≡ > Trò chơi > Xếp bài Klondike`.

## Luật chơi

Bộ bài được chia thành bảy cột, lá cuối của mỗi cột được lật ngửa; phần còn lại là chồng rút ở góc trên bên trái.
Hãy đưa cả 52 lá lên bốn chồng đích ở góc trên bên phải: mỗi chồng bắt đầu bằng một quân Át và xếp tăng dần theo một
chất đến quân K.

- Trong các cột, một lá được đặt lên lá lớn hơn nó một bậc và khác màu (một lá 7 đỏ lên một lá 8 đen). Một dãy xếp
  theo cách đó được di chuyển cùng nhau.
- Cột trống chỉ nhận một quân K (cùng mọi lá đã xếp trên nó).
- Khi các lá ngửa của một cột được chuyển đi, lá nằm dưới chúng sẽ được lật ngửa.
- Chồng rút chia bài sang chồng lật bên cạnh, mỗi lần một lá hoặc ba lá (xem Thiết lập); chỉ lá trên cùng của chồng
  lật là đánh được. Khi chồng rút hết bài, nó lấy lại chồng lật và chia lại.

## Cách chơi

Bằng chuột: nhấp vào một lá để nhấc nó lên cùng các lá nằm trên nó; nhấp vào một chồng để đặt chúng xuống đó. Nhấp vào
chồng rút sẽ rút bài. Nhấp đúp gửi một lá lên chồng đích của nó.

| Phím | Chức năng |
|---|---|
| `Left`, `Right` | Chuyển con trỏ từ chồng này sang chồng khác |
| `1`–`7` | Đến cột đó |
| `Up`, `Down` | Trong một cột: lá sẽ được nhấc lên (và cùng với nó là các lá bên dưới) |
| `Enter` | Nhấc lên, hoặc đặt xuống chồng tại con trỏ |
| `Esc` | Trả lại những gì đã nhấc (khi chưa nhấc gì: đóng cửa sổ) |
| `Space` | Rút bài từ chồng rút |
| `F`, `Ins` | Gửi lá tại con trỏ lên chồng đích của nó |
| `Ctrl+Z`, `Alt+Backspace` | Hoàn tác |
| `F3` | Đánh nốt phần còn lại: khi mọi lá đã ngửa, tất cả những gì còn lại tự lên chồng đích |
| `F2` | Chia mới |
| `F4` | Kết quả |
| `F5` | Thiết lập |

Những gì bạn đã nhấc được hiển thị màu vàng. Các lá úp của một cột được gộp thành một lá có ghi số lượng của chúng.
Số nước đi và thời gian được hiển thị phía trên bàn; đồng hồ bắt đầu chạy từ nước đi đầu tiên của bạn và dừng khi
bạn ở một cửa sổ khác.

## Kỷ lục

Với mỗi cách rút bài: số ván đã chơi và đã thắng, ván thắng nhanh nhất và ván thắng với ít nước đi nhất. Một ván được
tính là đã chơi ngay khi bạn đi một nước trong đó.

## Thiết lập

Rút bài: mỗi lần một lá, hoặc mỗi lần ba lá (khó hơn). OK chia bài lại. Giá trị này được lưu trong `navigator.ini`
dưới tên `draw` trong `[plugin_klondike]`.
