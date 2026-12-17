# Dịch vụ

*Tiện ích > Các plugin > Dịch vụ* liệt kê các dịch vụ của hệ thống và điều khiển chúng, thông qua systemd, OpenRC, runit hoặc
SysVinit.

![Cửa sổ Dịch vụ: bảy unit cùng trạng thái của chúng và việc chúng có khởi động cùng hệ thống hay không](shots/services.svg)

| Phím | Chức năng |
|---|---|
| `Enter` | Hiển thị chi tiết của một dịch vụ |
| `F3` | Hiển thị nhật ký của nó, và theo dõi nhật ký |
| `F4` | Sửa cấu hình của nó |
| `F5`, `F6`, `F7` | Khởi động, khởi động lại, nạp lại |
| `F8`, `Del` | Dừng, sau khi hỏi |
| `Ctrl+E`, `Ctrl+D` | Bật và tắt việc khởi động cùng hệ thống |
| `Ctrl+U` | Hiển thị các dịch vụ của riêng bạn |
| `Ctrl+A` | Hiển thị unit thuộc mọi loại |
| `Ctrl+S` | Lọc danh sách |
| `Ctrl+R` | Đọc lại danh sách |

Thay đổi một dịch vụ hệ thống thường cần quyền root, và bạn sẽ được đề nghị dùng quyền đó.
