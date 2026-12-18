# Snapshot

Plugin snapshots hiển thị các phiên bản trước của một thư mục hoặc một tệp, lấy từ các snapshot mà hệ thống tệp của bạn vốn đã lưu giữ:

| Loại | Nguồn gốc |
|---|---|
| snapper | Các snapshot Btrfs do snapper tạo (openSUSE, Fedora và các bản khác), kèm ngày và mô tả |
| Timeshift | Các snapshot của Timeshift, ở chế độ Btrfs và chế độ rsync (cả trên ổ đĩa khác) |
| ZFS | Các snapshot của một dataset ZFS |
| `.snapshot` | Các snapshot mà NetApp hoặc một máy chủ tệp khác cung cấp qua NFS hoặc SMB |

Không có gì bị thay đổi: các snapshot chỉ được đọc, và lấy lại một thứ gì đó chỉ là một lần sao chép thông thường.

## Phiên bản trước

`Ổ đĩa > Các plugin > Phiên bản trước...` liệt kê các snapshot có chứa thư mục của bảng hoạt động, mới nhất trước, theo ngày, loại, tên và mô tả. Một snapshot được tạo trước khi thư mục tồn tại sẽ ghi *(lúc đó chưa có)*. Chọn một snapshot: bảng hoạt động chuyển tới thư mục như nó đã có trong snapshot đó, còn bảng kia tới thư mục như hiện giờ. Để khôi phục một tệp, hãy sao chép nó sang bên kia bằng `F5`.

Khi bảng đã ở bên trong một snapshot, danh sách bắt đầu bằng *Phiên bản hiện tại*, mục này đưa bảng trở về thư mục như hiện giờ.

## So sánh với snapshot

`Ổ đĩa > Các plugin > So sánh với snapshot...` hỏi một snapshot theo cùng cách, đặt hai bảng cạnh nhau và mở cửa sổ *Đồng bộ*: mọi tệp khác nhau giữa snapshot và hiện tại, xuống tận cùng cả hai cây. Phím `F5` của cửa sổ này sao chép bên được chọn sang bên kia, như trong `So sánh thư mục`.

## Các phiên bản của một tệp

*Các phiên bản của tệp này*, trong menu chuột phải của một tệp (dưới *Plugin*), liệt kê bản sao của tệp đó trong mọi snapshot có chứa nó, mới nhất trước. Kích thước và ngày của chúng cho thấy bản nào khác nhau. `F3` xem một bản, `F5` sao chép nó trở lại, và `..` quay về thư mục.

## Khi không tìm thấy gì

- Thư mục nằm trên một hệ thống tệp không có snapshot (ext4, XFS không có snapshot LVM): không có gì để hiển thị.
- Các snapshot thuộc về root. Trên openSUSE, chỉ root mới đọc được `/.snapshots`, và plugin sẽ báo điều đó thay vì không tìm thấy gì. Hãy chạy Navigator với quyền root, hoặc cho người dùng của bạn quyền đọc các snapshot, để thấy chúng.
- Các snapshot ZFS được liệt kê theo tên mà không được xem bên trong, vì vậy một snapshot được tạo trước khi thư mục tồn tại chỉ bị phát hiện khi bạn mở nó.
