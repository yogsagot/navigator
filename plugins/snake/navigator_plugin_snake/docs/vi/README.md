# Rắn săn mồi

Điều khiển con rắn đi quanh bãi để tới mồi. Mỗi lần đớp mồi rắn dài thêm một ô và được điểm; đâm vào tường hoặc vào
chính mình là hết ván. Hãy chọn `≡ > Trò chơi > Rắn săn mồi`.

## Cách chơi

Trò chơi chờ phím mũi tên đầu tiên. Sau đó con rắn cứ đi theo hướng nó được rẽ lần cuối:

| Phím | Chức năng |
|---|---|
| Các phím mũi tên | Rẽ. Hai lần rẽ nhanh liên tiếp đều được giữ, nên quay đầu chữ U sát vẫn được; rẽ quay ngược lại bị bỏ qua |
| `Space`, `F3` | Tạm dừng, hoặc chơi tiếp (một phím mũi tên cũng chơi tiếp) |
| `F2` | Ván mới |
| `F4` | Điểm cao |
| `F5` | Thiết lập |
| `Esc` | Đóng cửa sổ |

Trò chơi tự tạm dừng mỗi khi bạn chuyển sang cửa sổ khác. Điểm, độ dài của rắn, tốc độ và điểm cao nhất tới lúc đó
được hiển thị phía trên bãi. Lấp đầy cả bãi là bạn thắng.

## Tính điểm

Mỗi lần đớp mồi được số điểm bằng tốc độ (1 đến 9), gấp đôi khi bật tường: ván nhanh hơn và khó hơn được nhiều điểm
hơn.

## Điểm cao

Mười ván tốt nhất được lưu lại, có tường và không tường riêng biệt. Một ván đủ tốt để vào danh sách sẽ hỏi tên bạn.

## Thiết lập

| Lựa chọn | Chức năng |
|---|---|
| Tốc độ | 1 (chậm nhất) đến 9 |
| Tường | Bật, mép bãi làm hết ván. Tắt, rắn ra ở phía bên kia (và được nửa điểm) |

OK bắt đầu một ván mới. Cả hai được lưu trong `navigator.ini` trong `[plugin_snake]` (`speed`, `walls`).
