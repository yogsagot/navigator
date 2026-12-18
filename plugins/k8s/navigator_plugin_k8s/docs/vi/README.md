# Kubernetes

Plugin Kubernetes mở trong một bảng các tệp bên trong các container của pod của bạn, giống như cách Navigator mở tệp
của một container Docker: duyệt, xem và sửa chúng, và sao chép tệp vào và ra bằng `F5`. Nó cũng mở một shell trong
một container. Nó chạy `kubectl` cho mỗi bước, nên `kubectl` phải được cài đặt và thiết lập cho cluster của bạn
(`kubectl get pods` chạy được).

## Mở một pod

`Tiện ích > Liên kết > Pod Kubernetes...` (hoặc *Pod Kubernetes...* dưới *Liên kết* trong hộp `Alt+F1`/`Alt+F2`) mở
một trình quản lý liên kết. Bên dưới các liên kết đã lưu của bạn, nó liệt kê mọi container đang chạy trong các pod
của context hiện tại, dưới dạng `namespace/pod/container`; chọn một mục rồi nhấn *Kết nối*. `Ctrl+R` đọc lại danh
sách. *Mới* giữ mục đã chọn thành một liên kết đã lưu.

Từ dòng lệnh: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, hoặc `nav k8s:///default/` cho namespace `default`
của context hiện tại.

## Những gì được hiển thị

Ba cấp đầu tiên là của cluster:

| Ở đâu | Những gì được liệt kê |
|---|---|
| Gốc | Các namespace của context |
| Một namespace | Các pod của nó, mỗi pod kèm thời điểm khởi động. Một pod không chạy vẫn được liệt kê, và khi vào nó sẽ cho biết lý do |
| Một pod | Các container của nó |
| Một container | Các tệp của nó, từ `/` |

Bên trong một container, mọi thứ hoạt động như trong một container Docker: xem, sửa, sao chép vào và ra, tạo thư mục,
đổi tên, xóa, thuộc tính, liên kết. Bản thân namespace, pod và container không thể thay đổi từ đây, và một tệp không
thể được di chuyển từ container này sang container khác trong một bước (thay vào đó nó được sao chép rồi xóa bản
gốc).

Một container cần có shell (`sh`) và các công cụ thông thường (`ls`, `stat`, `cat`) để đọc được tệp của nó. Một
container distroless (image chỉ chứa ứng dụng, không có bản phân phối) không có chúng, và Navigator sẽ báo điều đó.

## Một shell trong container

`Tiện ích > Shell từ xa > Pod Kubernetes...` chọn một container trong cùng trình quản lý liên kết đó và mở một shell
ở đó (`kubectl exec -it`), trong thư mục đã chọn, dùng `bash` khi container có nó. Cửa sổ đóng lại khi bạn thoát
shell; nó vẫn mở khi chính `kubectl` thất bại, để bạn có thể đọc lý do.

## Context

Context là host của địa chỉ: `k8s://prod/...` dùng context `prod` của `kubectl`, còn địa chỉ trống (`k8s:///...`)
dùng context hiện tại. Một tên context có dấu hai chấm hoặc dấu gạch chéo, chẳng hạn của một cluster EKS, được viết
dưới dạng mã hóa trong địa chỉ.
