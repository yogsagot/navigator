# Cửa sổ

Trình quản lý tệp, trình xem, trình soạn thảo và các công cụ đều mở trong cửa sổ riêng của chúng trên màn hình nền.
Menu *Cửa sổ* sắp xếp chúng.

## Làm việc với cửa sổ

| Phím | Tác dụng |
|---|---|
| `F9` | Đến cửa sổ tiếp theo |
| `Shift+F9` | Đến cửa sổ trước đó |
| `Alt+0` | Liệt kê các cửa sổ |
| `Alt+Z` | Phóng to cửa sổ ra toàn bộ màn hình nền, và trở lại |
| `Ctrl+F5` | Di chuyển cửa sổ bằng các phím mũi tên, hoặc đổi kích thước bằng `Shift` và các phím mũi tên; `Enter` giữ nguyên, `Esc` đưa về chỗ cũ |
| `Ctrl+F4` | Đóng cửa sổ |

*Cửa sổ > Lát gạch* và *Xếp chồng* sắp xếp mọi cửa sổ cùng lúc, và *Đóng tất cả* đóng tất cả chúng. Với chuột, kéo
một cửa sổ bằng cạnh trên của nó, đổi kích thước bằng góc dưới bên phải, và nhấp vào một cửa sổ để đưa nó lên
trước.

Mỗi cửa sổ có một số, được hiển thị trong danh sách cửa sổ.

## Hai khung nhìn của một văn bản

*Cửa sổ > Khung nhìn mới*, hoặc *Soạn thảo > Tệp > Khung nhìn mới*, mở cửa sổ thứ hai trên văn bản của trình soạn
thảo đang ở phía trước. Cả hai hiển thị cùng một văn bản: những gì bạn gõ ở cửa sổ này xuất hiện ở cửa sổ kia, và
chúng dùng chung một lịch sử hoàn tác và một lần lưu. Mỗi cửa sổ có con trỏ, vị trí cuộn và khối riêng, nên bạn có
thể làm việc ở hai chỗ của một tệp dài cùng lúc.

## Thao tác chạy nền

Một lần sao chép, di chuyển hoặc xóa có thể được đưa xuống chạy nền bằng *Chạy nền* trong hộp tiến độ của nó. Khi
đó một con số phần trăm trên thanh menu cho biết thao tác đã tiến đến đâu, và dấu `?` cho biết nó đang chờ câu trả
lời. *Cửa sổ > Thao tác chạy nền*, hoặc nhấp vào con số phần trăm, đưa hộp tiến độ trở lại; khi có nhiều thao tác
đang chạy, trước tiên nó liệt kê chúng, cũ nhất đứng đầu, với con trỏ trên thao tác đang chờ câu trả lời.

## Lưu màn hình nền

*Tùy chọn > Lưu desktop* giữ lại các cửa sổ đang mở: mỗi trình quản lý tệp với thư mục, kiểu xem và cách sắp xếp
của các bảng, mỗi trình soạn thảo trên tệp và vị trí của nó, mỗi trình xem trên tệp và vị trí của nó, mỗi bảng dữ
liệu trên bản ghi của nó, cửa sổ cây, cửa sổ Volume, máy tính, lịch, và vị trí của mọi cửa sổ. *Tùy chọn > Nạp
desktop* đóng các cửa sổ đang mở và đưa các cửa sổ đã lưu trở lại; bảng hoạt động vẫn ở thư mục hiện tại của nó,
trừ khi *Giữ thư mục* được đánh dấu chọn trên trang [Khởi động](settings.md#khởi-động) của cài đặt. Khi *Tự lưu
desktop* được đánh dấu chọn ở đó, màn hình nền được lưu khi bạn thoát và được đưa trở lại ở lần khởi động tiếp
theo; các thư mục được đưa ra trên [dòng lệnh](command-line.md) được ưu tiên hơn các thư mục đã lưu.

## Danh sách cửa sổ

`Alt+0`, hoặc *Cửa sổ > Danh sách*, liệt kê các cửa sổ đang mở, cửa sổ ở phía trước đứng đầu.

![Hộp thoại Trình quản lý cửa sổ liệt kê bốn cửa sổ: một trình soạn thảo, một trình xem, máy tính và trình quản lý tệp](shots/window-list.svg)

- *OK*, hoặc `Enter`, đến cửa sổ dưới con trỏ.
- Một chữ số đi thẳng đến cửa sổ có số đó.
- *Đóng* đóng cửa sổ dưới con trỏ. Danh sách vẫn mở, nên bạn có thể đóng nhiều cửa sổ.
- *Hủy* để mọi thứ như cũ.

## Bảng lệnh

`Alt+Shift+P`, hoặc *Bảng lệnh* trong menu `≡`, liệt kê mọi lệnh áp dụng được ở nơi bạn đang ở: các mục của các
menu, trong đó có các mục riêng của cửa sổ đang hoạt động, và các lệnh chỉ chạy được bằng phím. Mỗi lệnh được hiển
thị kèm phím của nó, và lệnh nào hiện không chạy được sẽ bị tô xám.

![Bảng lệnh với chữ 'copy' đã được gõ và ba lệnh khớp với nó](shots/command-palette.svg)

Gõ vài chữ cái của một lệnh, theo đúng thứ tự, để thu hẹp danh sách. `Enter` chạy lệnh dưới con trỏ, và `Esc` đóng
danh sách.
