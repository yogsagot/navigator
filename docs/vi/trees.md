# Cây thư mục

Cây hiển thị các thư mục, với các thư mục bên trong chúng được thụt lề bên dưới.

| Phím | Tác dụng |
|---|---|
| `Up`, `Down` | Di chuyển con trỏ |
| `Right` | Mở thư mục và đi vào nó |
| `Left` | Đến thư mục chứa nó |
| `+`, `-` hoặc `Space` | Mở hoặc đóng thư mục |
| `*` | Mở mọi thư mục |
| `Enter` | Chọn thư mục |
| `Ctrl+S` | Tìm: gõ phần đầu của một tên; `/` tiếp tục tìm bên trong thư mục vừa tìm thấy |

Cây hiển thị các thư mục ẩn khi bảng hiển thị chúng (`Ctrl+H`).

## Cây bên cạnh một bảng

`Ctrl+T` đặt một cây vào chỗ của bảng không hoạt động. Cây đi theo bảng hoạt động, và bảng cũng đi theo cây: dừng
con trỏ trên một thư mục trong cây sẽ hiển thị thư mục đó trong bảng. Khi bỏ chọn *Tự đổi thư mục* trên trang
[Panel tệp](settings.md#panel-tệp) của cài đặt, chỉ có `Enter` làm điều đó.

![Cây thư mục ở chỗ của một bảng, với đường dẫn của thư mục và số tệp được đếm bên dưới](shots/tree-panel.svg)

## Đổi thư mục

`Alt+T` mở một cây trong hộp thoại để chọn thư mục cho bảng hoạt động. *MkDir* tạo một thư mục dưới con trỏ, và
*Đọc lại* đọc lại cây.

![Hộp thoại Chọn thư mục: cây ở bên trái với con trỏ trên src, và các nút của nó ở bên phải](shots/change-directory.svg)

## Cửa sổ cây

![Cửa sổ Cây thư mục: các thư mục của dự án, src được mở và nằm dưới con trỏ, và số tệp trong đó cùng kích thước của chúng ở phía dưới](shots/tree-window.svg)

*Ổ đĩa > Cây thư mục* mở cây trong một cửa sổ riêng trên màn hình nền, cửa sổ này vẫn mở trong khi bạn làm việc ở
nơi khác. `Enter` trên một thư mục đưa bảng hoạt động của trình quản lý tệp đang hoạt động đến đó. Cửa sổ có menu
*Cây* riêng, với *Đọc lại* (`Ctrl+R`), *Tìm nhanh* (`Ctrl+S`) và *Đóng*; `Esc` cũng đóng nó.

## Dung lượng thư mục

*Ổ đĩa > Dung lượng thư mục* đo thư mục của bảng hoạt động và liệt kê những gì có trong đó theo kích thước, để bạn
thấy cái gì chiếm chỗ.

![Cửa sổ Dung lượng thư mục: kích thước của mỗi mục, tỷ lệ của nó dưới dạng thanh, và số mục nó chứa, lớn nhất đứng đầu](shots/directory-sizes.svg)

| Phím | Tác dụng |
|---|---|
| `Enter`, `Right` | Vào một thư mục |
| `Backspace`, `Left` | Quay ra |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sắp xếp theo tên, kích thước, số mục; nhấn lại để đảo ngược |
| `Ctrl+A` | Chuyển giữa kích thước của nội dung và dung lượng chiếm trên đĩa |
| `F8`, `Del` | Xóa, như trong một bảng |
| `Ctrl+R` | Đo lại |
