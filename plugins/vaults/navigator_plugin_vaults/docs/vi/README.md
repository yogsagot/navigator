# Kho mã hóa

Plugin vaults mở các kho mã hóa trong một bảng: bạn nhập mật khẩu, và bảng hiển thị các tệp bên trong đã được giải mã, để làm việc như với bất kỳ thư mục nào. Khóa kho sẽ đóng nó lại.

| Loại | Kho là gì | Cần gì |
|---|---|---|
| gocryptfs | Một thư mục chứa `gocryptfs.conf` | `gocryptfs` và FUSE |
| CryFS | Một thư mục chứa `cryfs.config` | `cryfs` và FUSE |
| VeraCrypt | Một tệp volume, `.hc` (hoặc `.tc` của TrueCrypt) | `veracrypt`, và quyền gắn (nó xin quyền này qua sudo) |

Một loại chưa cài chương trình của nó sẽ cho biết cần cài gì.

## Mở

- `Enter` trên `gocryptfs.conf` hoặc `cryfs.config` của một kho, hoặc trên một volume VeraCrypt.
- `Ổ đĩa > Các plugin > Kho mã hóa > Mở kho...`: kho dưới con trỏ, hoặc thư mục kho mà bảng đang ở trong.
- *Mở kho...* trong menu chuột phải của một kho (dưới *Plugin*).

Mật khẩu được hỏi trong một hộp thoại (hỏi lại nếu sai) và được chuyển cho công cụ một cách kín đáo: nó không bao giờ xuất hiện trên một dòng lệnh mà người dùng khác có thể thấy. Kho được mở trong một thư mục riêng của Navigator, và bảng chuyển tới đó. Các kho đang mở được liệt kê trong hộp `Alt+F1`/`Alt+F2`.

## Khóa

`Ổ đĩa > Các plugin > Kho mã hóa > Khóa kho` khóa kho mà bảng đang ở trong (hoặc hỏi kho nào, khi có nhiều kho đang mở), còn *Khóa tất cả* khóa mọi kho. Mỗi bảng ở bên trong kho trước hết quay về thư mục chứa kho, để không có gì giữ nó mở; một kho vẫn còn bận trong chốc lát sẽ được thử lại.

Khi Navigator thoát, các kho nó đã mở sẽ được khóa. Một kho bị để ngỏ bởi một phiên không kết thúc bình thường sẽ được dọn dẹp ở lần khởi động sau.

## Cài đặt

Trong `navigator.ini`, dưới `[plugin_vaults]`:

| Cài đặt | Tác dụng |
|---|---|
| `enter_opens_vault` | `Enter` trên tệp cấu hình hoặc volume của một kho sẽ mở kho (ban đầu bật); khi tắt, `Enter` mở nó như mọi tệp khác |
| `lock_on_exit` | Khóa các kho đang mở khi Navigator thoát (ban đầu bật) |
