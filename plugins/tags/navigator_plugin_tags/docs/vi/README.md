# Thẻ

Plugin thẻ cho phép bạn gắn thẻ cho tệp và thư mục bằng những từ của riêng bạn ("công việc", "hóa đơn", "cần đọc") và tìm lại chúng theo thẻ. Đây là các thẻ mà Dolphin của KDE dùng: chúng được lưu cùng mỗi tệp trong thuộc tính mở rộng `user.xdg.tags` của tệp, nên thẻ gắn trong Navigator hiện ra trong Dolphin và ngược lại, và chúng đi theo tệp khi tệp được sao chép hoặc di chuyển trên cùng loại ổ đĩa.

## Xem thẻ

- Trong các bảng, một tên đã gắn thẻ có dấu `•` phía sau.
- Hộp *Thiết lập cột* (`Alt+K`) có cột *Thẻ* cho chế độ xem chi tiết, ban đầu tắt, liệt kê các thẻ của mỗi tệp.
- `Alt+B` (thứ tự sắp xếp) có *theo thẻ*: các tệp đã gắn thẻ trước, nhóm theo thẻ của chúng, các tệp chưa gắn thẻ ở cuối.

## Gắn thẻ

Chọn các tệp (hoặc đặt con trỏ lên một tệp) rồi chọn `Tiện ích > Các plugin > Thẻ > Gắn thẻ...`, hoặc *Thẻ...* trong menu chuột phải của bảng (dưới *Plugin*). Hộp thoại hiển thị các thẻ mà tất cả các tệp cùng có, phân cách bằng dấu phẩy. Thay đổi chúng rồi nhấn `Enter`:

- thẻ bạn thêm được thêm vào mọi tệp đã chọn;
- thẻ bạn xóa được gỡ khỏi mọi tệp đã chọn;
- các thẻ khác của mỗi tệp được giữ nguyên.

Xóa trống dòng sẽ gỡ các thẻ chung. Thẻ không thể chứa dấu phẩy.

Thẻ được ghi giống như thuộc tính tệp (`Alt+E`), nên một plugin bảo vệ tệp của bạn có thể từ chối việc ghi, và *Với quyền root* được đề nghị ở nơi bạn thiếu quyền. `Tệp > Hoàn tác` (`Ctrl+Z`) đưa các thẻ về như cũ.

## Tìm theo thẻ

`Tiện ích > Các plugin > Thẻ > Tìm theo thẻ...` hỏi một thẻ và liệt kê mọi tệp và thư mục bên dưới thư mục của bảng có thẻ đó, không phân biệt chữ hoa chữ thường (`Red` tìm thấy `red`). Danh sách này là một danh sách kết quả tìm kiếm: làm việc với các tệp như trong bất kỳ bảng nào, và `..` đưa bạn quay lại.

## Thẻ hoạt động ở đâu

Chỉ trên các tệp trên ổ đĩa của máy tính này, và chỉ ở nơi hệ thống tệp lưu được thuộc tính mở rộng. Các hệ thống tệp thông thường của Linux có lưu (ext4, Btrfs, XFS, và tmpfs trên các nhân mới); ổ FAT và exFAT thì không, và một số thư mục chia sẻ qua mạng cũng không. Tệp ở đó đơn giản là không có thẻ. Tệp nén và bảng từ xa cũng không có thẻ.
