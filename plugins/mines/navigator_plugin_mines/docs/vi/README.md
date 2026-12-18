# Dò mìn

Trò dò mìn: một số ô của bãi mìn có giấu mìn. Hãy mở mọi ô không có mìn; ô bạn mở cho biết có bao nhiêu quả mìn
tiếp giáp với nó. Mở phải mìn là thua. Hãy chọn `≡ > Trò chơi > Dò mìn`.

## Cách chơi

Ô đầu tiên bạn mở không bao giờ là mìn, và nó mở ra một vùng để bắt đầu. Ô không có quả mìn nào xung quanh sẽ mở
luôn các ô bên cạnh. Hãy cắm cờ lên ô mà bạn chắc chắn; bộ đếm phía trên bãi mìn hiển thị số mìn còn lại trừ đi số
cờ bạn đã cắm.

| Chuột | Chức năng |
|---|---|
| Nút trái | Mở ô. Trên một số đã mở mà đã cắm đủ cờ quanh nó, mở mọi ô còn lại xung quanh |
| Nút phải | Cắm cờ lên ô; nhấp lần nữa: dấu hỏi (xem Thiết lập); lần nữa: bỏ trống |
| Nút giữa | Mở xung quanh một số đã mở, như nút trái làm trên số đó |

| Phím | Chức năng |
|---|---|
| Các phím mũi tên, `Home`, `End`, `PgUp`, `PgDn` | Di chuyển con trỏ |
| `Space`, `Enter` | Mở ô, hoặc mở xung quanh một số đã mở |
| `F`, `Ins` | Cờ, dấu hỏi, bỏ trống |
| `F2` | Ván mới |
| `F4` | Thời gian tốt nhất |
| `F5` | Thiết lập |
| `Esc` | Đóng cửa sổ |

Đồng hồ bắt đầu chạy từ ô đầu tiên và dừng khi bạn ở một cửa sổ khác.

## Thời gian tốt nhất

Mười thời gian tốt nhất được lưu lại cho mỗi bãi. Một thời gian đủ tốt để vào danh sách sẽ hỏi tên bạn.

## Thiết lập

| Lựa chọn | Chức năng |
|---|---|
| Bãi | Người mới (9 × 9, 10 mìn), Trung bình (16 × 16, 40 mìn), Chuyên gia (30 × 16, 99 mìn), hoặc Tùy chỉnh |
| Rộng, Cao, Mìn | Bãi tùy chỉnh: rộng từ 5 đến 30, cao từ 5 đến 16, ít nhất một quả mìn và một ô trống |
| Dấu hỏi | Nhấp phải lần thứ hai lên cờ sẽ biến nó thành dấu hỏi; khi tắt, lần nhấp đó gỡ cờ |

OK bắt đầu một ván mới. Các giá trị này được lưu trong `navigator.ini` trong `[plugin_mines]`.
