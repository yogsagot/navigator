# Làm việc với quyền root

Khi một bước trên đĩa của bạn bị từ chối vì bạn thiếu quyền, Navigator có thể làm lại bước đó với quyền root. Nó
hỏi mật khẩu của bạn qua `sudo`, hoặc để `pkexec` hỏi. Mật khẩu không được lưu giữ, nhưng quyền root vẫn mở thêm
vài phút sau bước cuối cùng dùng đến nó, và đóng lại khi Navigator thoát.

## Câu hỏi Với quyền root

Khi việc sao chép, di chuyển, xóa, đổi tên, tạo thư mục hay liên kết, thay đổi thuộc tính, lưu trong trình soạn
thảo hoặc đọc một tệp bị từ chối, thông báo sẽ đề nghị *Với quyền root*: bên cạnh *Bỏ qua* và *Hủy* khi còn các
tệp khác để tiếp tục, như khi sao chép hay xóa, và chỉ bên cạnh *Hủy* trong các trường hợp khác. Chọn nó, nhập mật
khẩu, và bước đó được làm lại với quyền root -- cùng mọi bước sau đó của cùng thao tác, mà không hỏi lại.

Đi vào một thư mục bạn không có quyền đọc cũng đặt ra câu hỏi đó. Khi được trả lời, bảng liệt kê thư mục với quyền
root: đường dẫn của nó hiển thị là `root:///path`, và việc sao chép, xóa, xem, soạn thảo và các thao tác khác hoạt
động ở đó như ở mọi nơi khác. Các lệnh sẽ chạy dưới tên bạn chứ không phải root, như *Vào panel* và *Hiện liên
kết cứng*, bị làm mờ ở đó. Đi lên một thư mục bạn có quyền đọc sẽ đưa bảng trở về đĩa.

## Quyền root

*Tiện ích > Nâng quyền root* hỏi mật khẩu một lần và giữ quyền root mở: cho tới khi nó được đóng, một thư mục bạn
không có quyền đọc sẽ mở với quyền root mà không hỏi, và [bảng điều khiển (console)](console.md) chạy một shell
root đi theo bảng. Trong khi quyền root đang mở, *ROOT* được hiển thị trên thanh menu bên cạnh đồng hồ, và trên
thanh phím khi thanh menu bị ẩn hoặc bảng điều khiển đang hiển thị.

*Tiện ích > Đóng quyền root* -- cũng chính mục đó, được đổi tên khi quyền root đang mở -- hoặc nhấp vào *ROOT* sẽ
đóng nó: các bảng đang duyệt với quyền root quay về đĩa, và bảng điều khiển quay về shell của chính bạn.

Quyền root cũng tự đóng sau khi không được dùng một thời gian, và luôn đóng khi Navigator thoát.

## Cài đặt

Trên trang [Hệ thống](settings.md#hệ-thống) trong phần cài đặt:

- *Quyền root* chọn cách trở thành root: *Tự động* dùng `sudo`, nếu không có thì `pkexec`; *sudo* và *pkexec* dùng
  đúng chương trình đó; *Không đề nghị* tắt tính năng này. Với *Không đề nghị*, hoặc khi không có chương trình nào
  trong hai chương trình đó được cài, sẽ không có gì đề nghị *Với quyền root*.
- *Giữ root khi nhàn rỗi* là số phút quyền root vẫn mở sau bước cuối cùng của nó. Với `0`, nó đóng ngay khi mỗi
  thao tác kết thúc.

Nếu bạn đã chạy Navigator với quyền root, sẽ không có gì được đề nghị: mọi bước đều là của root.
