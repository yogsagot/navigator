# Kết nối

Cách đưa một bảng lên máy chủ, và cách giữ lại các kết nối bạn dùng. Mỗi loại địa điểm là gì, và các cách khác để
tới đó, được trình bày trong [Những nơi ngoài đĩa](drives.md).

## Trình quản lý liên kết

Mỗi mục của *Tiện ích > Liên kết*, như *SSH (SFTP)* (`Alt+F11`), mở danh sách các kết nối đã giữ cho giao thức đó
ở bên trái và các dòng của một kết nối ở bên phải.

![Hộp thoại liên kết SSH: ba kết nối đã lưu ở bên trái, tên, máy chủ, tên đăng nhập, cổng và thư mục của kết nối đầu tiên ở bên phải](shots/link-manager.svg)

- Hộp thoại mở ra với các dòng trống. Điền vào rồi nhấn *Kết nối* cho một kết nối không cần giữ lại.
- Chọn một kết nối trong *Đã lưu* để đưa nó vào các dòng. Nhấp đúp sẽ kết nối tới nó.
- *Mới* tạo một kết nối được giữ lại, dưới một cái tên bạn có thể gõ đè lên. *Lưu* giữ lại những gì bạn đã thay
  đổi; một kết nối đã thay đổi được đánh dấu `*`, và rời khỏi nó sẽ hỏi có lưu không. *Xóa* gỡ bỏ kết nối.
- *Kết nối* đưa bảng hoạt động tới đó. Khi mở từ *Tiện ích > Shell từ xa*, nút này mở một shell trong một cửa sổ.

Các dòng là những dòng của [một kết nối](#một-kết-nối). Mỗi dòng nhớ những gì nó đã chứa trước đây; `Down` trên
một dòng mở lịch sử của nó.

Trình quản lý SSH có thêm ba mục:

- *Tùy chọn ssh* được truyền cho `ssh` khi mở một shell từ xa.
- *Chuyển tiếp* cài đặt các [chuyển tiếp cổng](#chuyển-tiếp-cổng) của kết nối.
- *Chép khóa* đặt một khóa công khai của bạn lên máy chủ, để các lần kết nối sau không cần mật khẩu.

*Cấu hình* của trình quản lý rclone chạy `rclone config` để thiết lập các remote.

## Một kết nối

![Hộp thoại liên kết SSH đã điền: máy chủ, tên đăng nhập, cổng, thư mục và tên, và Giữ trong danh sách Liên kết](shots/connect.svg)

| Dòng | Ý nghĩa |
|---|---|
| *Máy chủ* | Tên hoặc địa chỉ của máy chủ. Với SSH, một tên `Host` từ `~/.ssh/config` cũng dùng được, và những gì tệp đó ghi sẽ điền vào tên đăng nhập và cổng còn để trống |
| *Đăng nhập* | Người dùng để kết nối |
| *Cổng* | Cổng, khi nó không phải cổng thông thường của giao thức |
| *Thư mục* | Nơi bảng bắt đầu trên máy chủ |
| *Tên* | Tên dùng để giữ kết nối |

Các dòng hơi khác nhau giữa các giao thức: một kết nối FTP có *Mã hóa bằng TLS*, biến nó thành FTPS, còn một địa
điểm GVfs/KIO chỉ có *Tên* và *URI*.

*Giữ trong danh sách Liên kết* lưu kết nối dưới tên của nó, để kết nối lại chỉ bằng một bước.

## Mật khẩu và cụm mật khẩu

Mật khẩu của máy chủ, hoặc cụm mật khẩu của một khóa riêng, được hỏi khi kết nối cần đến. *Lưu vào keyring* ghi
nhớ nó trong keyring của desktop, để không bị hỏi lại. Tùy chọn này chỉ được hiển thị khi có keyring để lưu.

## Khóa máy chủ lạ

Lần đầu bạn kết nối tới một máy chủ SSH, khóa máy chủ của nó chưa có trong `~/.ssh/known_hosts`, và bạn được hỏi
có tiếp tục không, như `ssh` vẫn hỏi.

![Câu hỏi Máy chủ SSH lạ: máy chủ, loại khóa và dấu vân tay của nó, và các nút Chấp nhận, Lưu và Hủy](shots/host-key.svg)

- *Chấp nhận* tin cậy khóa chỉ cho kết nối này.
- *Lưu* còn ghi nó vào `~/.ssh/known_hosts`, để bạn không bị hỏi lại.
- *Hủy* không kết nối.

Trước khi chấp nhận, hãy so sánh dấu vân tay được hiển thị với dấu vân tay bạn nhận được từ người quản trị máy chủ.

## Chuyển tiếp cổng

*Chuyển tiếp* trong trình quản lý SSH liệt kê các chuyển tiếp cổng của một kết nối. *Thêm*, *Sửa* và *Xóa* thay
đổi danh sách, danh sách này được giữ cùng kết nối khi bạn lưu nó.

![Hộp thoại Chuyển tiếp cổng: hai chuyển tiếp cục bộ, một từ xa và một SOCKS động, với Thêm, Sửa và Xóa](shots/port-forwards.svg)

| Loại | Tác dụng |
|---|---|
| *Cục bộ (-L)* | Một cổng trên máy này dẫn tới đích, đích được truy cập từ máy chủ |
| *Từ xa (-R)* | Một cổng trên máy chủ dẫn tới đích, đích được truy cập từ máy này |
| *Động, SOCKS (-D)* | Một cổng trên máy này là một proxy SOCKS đi qua máy chủ |

*Địa chỉ lắng nghe* và *Cổng lắng nghe* là đầu chờ các kết nối, còn *Máy chủ đích* và *Cổng đích* là nơi chúng
được gửi tới. Chuyển tiếp động không có đích.

## Liên kết đã lưu

*Tiện ích > Liên kết đã lưu* liệt kê các kết nối đã giữ của mọi giao thức trong một hộp thoại. *Kết nối* mở kết nối
dưới con trỏ, *Sửa* thay đổi nó, *Thêm* tạo một kết nối mới và *Xóa* gỡ bỏ nó. Các thay đổi được giữ khi bạn rời
hộp thoại bằng *OK*.

![Hộp thoại Liên kết đã lưu: năm kết nối qua SFTP, FTP, SMB và S3, mỗi kết nối với tên, giao thức và máy chủ](shots/saved-links.svg)

*Tiện ích > Ngắt kết nối*, `Alt+H`, đóng một kết nối; bảng đang hiển thị nó sẽ quay về đĩa.
