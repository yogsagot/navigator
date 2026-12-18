# Ảnh

Plugin ảnh hiển thị trong các bảng những gì EXIF của một hình ảnh cho biết, đổi tên hình ảnh theo thời điểm chụp và
biến đổi nhiều hình ảnh cùng lúc. Plugin cần Pillow, thư viện xử lý ảnh của Python (`pip install Pillow`); thiếu nó,
các lệnh bị làm mờ và cho biết điều đó.

## Trong các bảng

Hộp *Thiết lập cột* (`Alt+K`) có ba cột cho chế độ xem chi tiết, ban đầu đều tắt:

| Cột | Hiển thị gì |
|---|---|
| *Ngày chụp* | Thời điểm hình ảnh được chụp, như máy ảnh đã ghi |
| *Máy ảnh* | Hãng và kiểu máy ảnh |
| *Điểm ảnh* | Chiều rộng và chiều cao của nó, theo cách nó được nhìn thấy (một hình ảnh mà máy ảnh ghi là đã xoay sẽ được hiển thị đã xoay) |

`Alt+B` (thứ tự sắp xếp) có *theo ngày chụp*: các hình ảnh từ cũ nhất, rồi đến các tệp không cho biết được chụp khi
nào.

Các hình ảnh chỉ được đọc khi một trong các cột này đang hiển thị, hoặc bảng được sắp xếp theo ngày chụp, nên plugin
không tốn gì trong một thư mục mà bạn không dùng chúng. Hình ảnh JPEG, TIFF, PNG, WebP và (với các plugin của Pillow
cho chúng) HEIC và AVIF đều được đọc.

## Đổi tên theo ngày chụp

Chọn các hình ảnh và chọn `Tiện ích > Các plugin > Ảnh (EXIF) > Đổi tên theo ngày chụp...`, hoặc cùng mục đó trong
menu chuột phải của một hình ảnh (dưới *Plugin*). Lệnh này mở hộp thoại đổi tên hàng loạt (`Alt+A`) với ngày chụp của
mỗi hình ảnh làm thời gian của nó và mẫu tên `[Y]-[M]-[D]_[h][m][s]`, nên `IMG_4021.jpg` trở thành
`2026-07-14_183302.jpg`. Mọi thứ hộp thoại làm được đều có ở đó: đổi mẫu (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), xem mọi
tên mới trước khi bất cứ thứ gì được đổi tên, và hoàn tác việc đổi tên bằng `Ctrl+Z`. Một hình ảnh không cho biết
được chụp khi nào sẽ dùng thời gian của tệp chứa nó.

Mẫu bạn bắt đầu ở đây không được giữ làm mẫu riêng của hộp thoại: lần `Alt+A` tiếp theo bắt đầu từ mẫu bạn dùng lần
cuối ở đó.

## Biến đổi ảnh

Chọn các hình ảnh và chọn `Tiện ích > Các plugin > Ảnh (EXIF) > Biến đổi ảnh...`:

| Lựa chọn | Làm gì |
|---|---|
| *Xoay thẳng* | Xoay mỗi hình ảnh theo cách máy ảnh ghi lại rằng nó được cầm, để ở đâu nó cũng hiện đúng chiều |
| *Thu nhỏ* | Thu nhỏ một hình ảnh có cạnh dài nhất lớn hơn số điểm ảnh đã cho; hình nhỏ hơn được giữ nguyên |
| *Bỏ siêu dữ liệu* | Bỏ đi EXIF (máy ảnh, các thiết lập, nơi chụp) và hồ sơ màu. Hãy làm việc này trước khi chia sẻ hình ảnh |
| *Giữ thời gian tệp* | Các tệp mới giữ thời gian sửa đổi của bản gốc |
| *Định dạng tệp* | Lưu thành JPEG, PNG, WebP hoặc TIFF, hoặc mỗi hình ở định dạng riêng của nó |
| *Chất lượng* | Cho JPEG và WebP: 95 khó phân biệt với bản gốc, thấp hơn thì nhỏ hơn |
| *Ghi* | Đè lên bản gốc, hoặc thành tệp mới có thêm hậu tố vào tên (`photo_edited.jpg`) |

Lưu lại một tệp JPEG mỗi lần đều làm mất một chút chất lượng, dù chọn gì đi nữa. Chuyển sang định dạng khác sẽ ghi một
tệp mới (`photo.png`) và giữ nguyên bản gốc. Mỗi hình ảnh được ghi trọn vẹn hoặc không ghi gì: hình nào lỗi sẽ được
liệt kê ở cuối, còn những hình khác vẫn được xử lý.
