# Amazon S3

Plugin S3 mở các bucket trong một bảng: trên Amazon S3, hoặc trên bất kỳ dịch vụ nào dùng giao thức của nó, như MinIO,
Ceph, Cloudflare R2, Backblaze B2, Wasabi hay DigitalOcean Spaces. Duyệt chúng, xem và sửa tệp, và sao chép tệp vào và
ra bằng `F5`. Nó cần gói Python `boto3`, gói này được cài cùng với plugin.

## Mở một bucket

`Tiện ích > Liên kết > S3 (Amazon S3)...` (hoặc *S3* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở một trình quản
lý liên kết giống như của các giao thức khác (trang *Kết nối* trong Trợ giúp), với các dòng sau:

| Dòng | Ý nghĩa |
|---|---|
| *Điểm cuối* | Địa chỉ của dịch vụ. Một liên kết mới bắt đầu với địa chỉ của Amazon, `s3.amazonaws.com`; một địa chỉ theo vùng như `s3.eu-west-1.amazonaws.com` cũng dùng được. Mọi địa chỉ khác, như `minio.lan:9000`, là một dịch vụ riêng |
| *Khóa truy cập* | Bạn là ai. Để trống thì dùng thông tin xác thực AWS đã thiết lập sẵn (môi trường, `~/.aws`, vai trò của instance); tên một profile trong `~/.aws` thì dùng profile đó; mọi giá trị khác là ID của một khóa truy cập, và khóa bí mật của nó được hỏi như một mật khẩu |
| *Bucket/thư mục* | Bucket, và một thư mục bên trong nó, nơi bảng bắt đầu. Để trống thì liệt kê các bucket |
| *Mã hóa bằng TLS (HTTPS)* | Khi được đánh dấu, dịch vụ được truy cập qua HTTPS (`s3://`); khi không đánh dấu, qua HTTP thường (`s3+http://`), như một MinIO trên máy bên cạnh thường dùng |

Khóa bí mật có thể được lưu trong keyring của desktop khi được hỏi; nó không bao giờ được ghi ở nơi nào khác.

Từ dòng lệnh: `nav s3://s3.amazonaws.com/bucket/dir`, hoặc `nav s3+http://KEY@minio.lan:9000/bucket`.

## Những gì được hiển thị

Thư mục gốc liệt kê các bucket của tài khoản. Một khóa không được phép liệt kê chúng vẫn có thể mở một bucket theo
tên. Bên trong một bucket, thư mục là các tiền tố của đối tượng tính đến một dấu `/`.

- Một tệp được tải lên nguyên vẹn khi được sao chép vào: tệp lớn được gửi lên từng phần trong lúc được đọc.
- Đổi tên một tệp sẽ sao chép nó trên máy chủ và xóa bản gốc. Một thư mục được sao chép rồi xóa.
- Đối tượng không có quyền, chủ sở hữu hay liên kết để đặt, và thời gian của chúng là lúc chúng được tải lên.

## Khi gặp lỗi

Một điểm cuối không truy cập được sẽ đóng kết nối, và bảng quay về đĩa. Khóa bí mật sai sẽ được hỏi lại. Khi hoàn toàn
không có thông tin xác thực, Navigator yêu cầu nhập một khóa truy cập hoặc thiết lập một khóa truy cập trong `~/.aws`.
