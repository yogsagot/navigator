# Bảng

Trình quản lý tệp hiển thị hai bảng cạnh nhau, mỗi bảng liệt kê các tệp của một thư mục. Một trong hai là bảng hoạt
động: nó có thanh con trỏ, các lệnh làm việc trên các tệp của nó và thường đề xuất thư mục của bảng kia làm nơi đặt
kết quả.

![Một bảng: thư mục trước, sau đó là các tệp kèm kích thước, và ba dòng về tệp dưới con trỏ](shots/panel.svg)

## Di chuyển

| Phím | Tác dụng |
|---|---|
| `Tab` | Chuyển sang bảng kia |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Di chuyển con trỏ |
| `Enter` | Vào một thư mục hoặc tệp nén, chạy một chương trình, hoặc mở một tệp |
| `Backspace`, `Ctrl+PgUp` | Đến thư mục cha |
| `Ctrl+\` | Đến thư mục gốc |
| `Ctrl+R` | Đọc lại thư mục |
| `Alt+Backspace` | Liệt kê các thư mục bạn đã vào |
| `Alt+=` | Hiện cùng thư mục đó ở bảng kia |
| `Ctrl+U` | Hoán đổi hai bảng |

Gõ chữ cái sẽ viết lên dòng lệnh dưới các bảng; xem [dòng lệnh](console.md).

Bảng tự đọc lại thư mục của nó khi có gì đó thay đổi trong thư mục.

## Các kiểu xem

`Ctrl+Y` lần lượt chuyển qua ba kiểu xem của một bảng:

![Một bảng ở kiểu xem chi tiết: tên, kích thước, thuộc tính và ngày của mỗi tệp theo cột](shots/panel-detailed.svg)

- *Đơn giản*: tên và kích thước.
- *Chi tiết*: tên cùng kích thước, thuộc tính, chủ sở hữu và ngày theo cột. `Alt+K` chọn các cột.
- *Danh sách*: chỉ có tên, xếp thành nhiều cột.

Ở kiểu xem đơn giản và chi tiết, `Left` và `Right` cuộn các tên dài. Ở kiểu xem chi tiết, nhấp vào tiêu đề của một
cột sẽ sắp xếp theo cột đó, và nhấp lần thứ hai sẽ đảo ngược thứ tự.

`Ctrl+H` hiện hoặc ẩn tệp ẩn, và `Alt+I` hiện hoặc ẩn các dòng dưới danh sách.

## Sắp xếp

`Alt+B` chọn thứ tự của một bảng: theo tên, phần mở rộng, kích thước, thời gian, thuộc tính, chủ sở hữu hoặc loại,
theo chiều tăng hay giảm, hoặc không sắp xếp. Thư mục được liệt kê trước tệp.

## Đánh dấu tệp

Các lệnh làm việc trên các tệp đã đánh dấu, hoặc trên tệp dưới con trỏ khi không có tệp nào được đánh dấu.

| Phím | Tác dụng |
|---|---|
| `Ins`, hoặc `Space` khi dòng lệnh trống | Đánh dấu hoặc bỏ đánh dấu tệp rồi di chuyển xuống |
| `Gray +` | Đánh dấu các tệp khớp với một mặt nạ |
| `Gray -` | Bỏ đánh dấu các tệp khớp với một mặt nạ |
| `Gray *` | Đảo ngược các dấu |
| `Ctrl+A` | Đánh dấu tất cả |

Với chuột, nút giữa đánh dấu một tệp, và kéo khi giữ nút đó sẽ đánh dấu mọi tệp đi qua. `Shift` hoặc `Ctrl` cùng
với nhấp chuột trái sẽ đánh dấu từ con trỏ đến tệp được nhấp.

Các dòng dưới danh sách cho biết có bao nhiêu tệp được đánh dấu và tổng kích thước của chúng.

## Tìm nhanh

`Ctrl+S` bắt đầu tìm theo tên: gõ vài chữ cái đầu và con trỏ đến tên đầu tiên bắt đầu bằng chúng. Nhấn `Ctrl+S`
lần nữa sẽ đến tên tiếp theo. `Esc` kết thúc việc tìm; mọi phím khác cũng kết thúc nó và làm việc vốn có của phím
đó, nên `Enter` đi thẳng vào thư mục vừa tìm thấy.

## Sao chép qua bộ nhớ tạm

`Ctrl+C` sao chép vùng chọn và `Ctrl+X` cắt nó; `Ctrl+V` ở một thư mục khác dán các tệp vào đó, hỏi giống như
[Sao chép và di chuyển](file-operations.md#sao-chép-và-di-chuyển). `Esc` bỏ qua các tệp đó. Các phím này tác dụng trên bảng
khi dòng lệnh trống.

## Phía bên kia

Phía không hoạt động có thể hiện thứ khác ở chỗ của bảng:

| Phím | Nội dung hiển thị |
|---|---|
| `Ctrl+T` | Cây thư mục |
| `Ctrl+Q` | Xem nhanh tệp dưới con trỏ |
| `Ctrl+L` | [Thông tin](#bảng-thông-tin) về thư mục, đĩa và tệp dưới con trỏ |

Nhấn lại cùng phím đó sẽ đưa bảng trở lại. `Ctrl+F1` và `Ctrl+F2` ẩn phía bên trái và bên phải, `Ctrl+P` ẩn phía
không hoạt động, còn `Alt+Left` và `Alt+Right` di chuyển đường chia giữa hai phía.

`Alt+F12` chuyển sang cột Miller: một hàng các cột hẹp, mỗi cột cho một thư mục trên đường đi, kèm bản xem trước
của thứ nằm dưới con trỏ.

![Cột Miller: thư mục src, thư mục navkit bên trong nó với widget.py dưới con trỏ, và phần đầu văn bản của widget.py](shots/miller.svg)

## Bảng thông tin

`Ctrl+L` đặt thông tin về bảng hoạt động vào chỗ của bảng kia, và nhấn `Ctrl+L` lần nữa sẽ đưa bảng trở lại. Nó
đi theo bảng hoạt động khi bạn di chuyển:

![Bảng thông tin: thư mục và các tổng số của nó, tệp dưới con trỏ với loại, kích thước, thời gian, thuộc tính, chủ sở hữu và liên kết, kích thước đĩa, dung lượng trống và nhãn, và bộ nhớ](shots/info-panel.svg)

- tên thư mục, số tệp trong đó và kích thước của chúng;
- tệp dưới con trỏ: loại, kích thước, thời gian, thuộc tính, chủ sở hữu, số liên kết và inode. Một hình, một âm
  thanh, một video, một PDF và một chương trình có thêm thông tin: kích thước theo điểm ảnh, độ dài, các luồng,
  số trang hoặc các thư viện mà chương trình cần. Thông tin về âm thanh hay video cần có `ffprobe` của FFmpeg;
- hệ thống tệp chứa thư mục: kích thước, dung lượng trống, và thiết bị hoặc nhãn của nó. Trên máy chủ, đó là máy
  chủ và cách kết nối được thực hiện; trong tệp nén, đó là tệp nén;
- bộ nhớ của máy tính, phần các chương trình còn có thể dùng, và phần chính Navigator chiếm;
- tệp thông tin của thư mục, `DirInfo` hoặc `File_ID.DIZ`, nếu có.

Khi có nhiều hơn mức hiển thị được, `Tab` chuyển bàn phím vào đó để cuộn bằng các phím mũi tên, `PgUp` và `PgDn`;
bánh xe chuột cũng cuộn được. Trang [Panel thông tin](settings.md#panel-thông-tin) của cài đặt chọn những dòng được
hiển thị.

## Nhiều trình quản lý tệp

`Ctrl+F3` mở thêm một cửa sổ trình quản lý tệp. Xem [Cửa sổ](windows.md) về cách chuyển giữa các cửa sổ.

## Mặt nạ tệp

Nhiều hộp thoại nhận một mặt nạ tệp. Mặt nạ là một hoặc nhiều mẫu cách nhau bởi `;`, trong đó `*` đại diện cho văn
bản bất kỳ và `?` cho một ký tự bất kỳ. Mẫu bắt đầu bằng `-` loại trừ những gì nó khớp, và mẫu cuối cùng khớp với
một tên sẽ quyết định: `*;-*.bak` là mọi tệp trừ các bản sao lưu.

## Tùy chọn bảng

`Alt+S`, hoặc *Panel > Thiết lập panel*, đặt cách bảng hoạt động liệt kê các tệp của nó. Các lựa chọn tương tự cho
mọi bảng mới nằm trên trang *Mặc định panel* của [cài đặt](settings.md#mặc-định-panel).

- *Sắp xếp theo* chọn thứ tự: theo tên, phần mở rộng, kích thước, thời gian, thuộc tính, chủ sở hữu hoặc loại,
  hoặc không sắp xếp. *Thứ tự đảo ngược* đảo chiều thứ tự đó.
- *Dung lượng thư mục* tính kích thước của từng thư mục và hiển thị nó.
- *Tệp hiện tại*, *Tệp đã chọn*, *Tổng* và *Dung lượng trống* chọn các dòng hiển thị dưới danh sách.
- *Tô sáng tệp* tô màu các tệp theo loại của chúng.
- *Tệp thực thi trước* và *Tệp nén trước* liệt kê các tệp đó trước những tệp khác.
- *Mẫu tệp* giới hạn bảng ở các tệp khớp với một [mặt nạ](#mặt-nạ-tệp).

## Bộ lọc

`Alt+Del`, hoặc *Panel > Vùng chọn > Bộ lọc nâng cao*, chọn những tệp mà bảng hiển thị theo phần mở rộng của
chúng. Hộp thoại liệt kê `*` và một mặt nạ cho mỗi phần mở rộng có trong thư mục.

![Hộp thoại Bộ lọc: một mặt nạ cho mỗi phần mở rộng trong thư mục, hai trong số đó được đánh dấu](shots/filter.svg)

- `Space` hoặc `Ins` đánh dấu một mặt nạ và chuyển sang mặt nạ tiếp theo. `+` đánh dấu tất cả, `-` bỏ hết, và `*`
  đảo ngược các dấu.
- *Hiện* khiến bảng hiển thị các mặt nạ đã đánh dấu, hoặc mặt nạ dưới con trỏ khi không có mặt nạ nào được đánh
  dấu.
- *Ẩn* khiến bảng bỏ chúng ra.
- *Đóng* đóng hộp thoại. Hộp thoại vẫn mở sau *Hiện* và *Ẩn*, để bạn có thể tiếp tục chọn.

Chọn `*` sẽ hiển thị lại tất cả.

## Tìm tệp

`Alt+F7`, hoặc *Tệp > Tìm*, tìm tệp theo tên và theo nội dung.

![Hộp thoại Tìm tệp: một mặt nạ tệp, văn bản cần tìm, các tùy chọn và phạm vi](shots/find-file.svg)

- *Mẫu tệp* là những tên cần tìm. Một từ đơn giản không có `*` và không có dấu chấm sẽ tìm mọi tên bắt đầu bằng nó.
- *Chuỗi tìm* giới hạn việc tìm ở các tệp chứa văn bản đó. Để trống để chỉ tìm theo tên.

### Tùy chọn

- *Tìm kiếm nâng cao* áp dụng thêm các giới hạn đặt bằng nút *Nâng cao*.
- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường trong văn bản.
- *Tìm đệ quy* tìm cả trong các thư mục con.
- *Nguyên từ* bỏ qua văn bản là một phần của từ dài hơn.
- *Biểu thức chính quy* đọc văn bản như một biểu thức chính quy, khớp qua nhiều dòng.

### Phạm vi

- *Toàn bộ đĩa* tìm trên toàn bộ đĩa chứa bảng.
- *Thư mục hiện tại* tìm trong thư mục của bảng.
- *Mọi ổ đĩa* tìm trên mọi đĩa.

### Kết quả

Các tệp tìm thấy được liệt kê trong bảng, với tiêu đề *Tìm:* và mặt nạ. Bạn có thể xem, sửa, sao chép và xóa chúng
ở đó như mọi tệp khác; dòng dưới bảng cho biết mỗi tệp nằm trong thư mục nào. `Enter` trên `..` quay lại thư mục
bạn đã tìm từ đó.

### Tìm kiếm nâng cao

Nút *Nâng cao* đặt các giới hạn có tác dụng khi *Tìm kiếm nâng cao* được đánh dấu chọn:

- *Ngày sau* và *Ngày trước* giới hạn các tệp theo thời điểm chúng bị thay đổi. Ngày được viết theo dạng
  năm-tháng-ngày, ví dụ `2026-01-31`.
- *Kích thước lớn hơn* và *Kích thước nhỏ hơn* giới hạn chúng theo kích thước.
- *Loại* giới hạn chúng ở tệp thực thi, liên kết tượng trưng, tệp ẩn, tệp chỉ đọc, hoặc liên kết hỏng.

*Xóa hết* bỏ mọi giới hạn.

### Thay thế trong tệp

`Alt+Shift+F7` mở cùng hộp thoại đó với thêm một dòng, *Thay bằng*. Nó tìm các tệp theo cùng cách và thay thế văn
bản trong từng tệp.

## Tạo tệp danh sách

`Alt+L`, hoặc *Panel > Tạo tệp danh sách*, ghi tên các tệp đã đánh dấu vào một tệp văn bản.

![Hộp thoại Tạo tệp danh sách: tên danh sách, một hành động cho mỗi tệp và hai tùy chọn](shots/make-list.svg)

- *Tên tệp* là tệp cần ghi. Nếu tệp đã có, bạn sẽ được hỏi có thay thế nó hay ghi thêm vào cuối.
- *Hành động*, khi được điền, biến danh sách thành một script: mỗi tệp một dòng, với tên tệp được đặt vào văn bản
  bạn đưa ra. Nhiều dòng cho mỗi tệp được phân cách bằng `;`.
- *Lưu đường dẫn vào tệp danh sách* ghi toàn bộ đường dẫn của mỗi tệp, không chỉ tên của nó.
- *Tự xác định có cần đường dẫn* chỉ ghi đường dẫn cho tệp không nằm trong chính thư mục của tệp danh sách.

Trong một hành động, các ký hiệu sau đại diện cho các phần của tên mỗi tệp:

| Bạn viết | Trở thành |
|---|---|
| `!` | Tên không có phần mở rộng |
| `.!` | Phần mở rộng, kèm dấu chấm |
| `!\` | Thư mục của tệp, kết thúc bằng `/` |
| `!/` | Thư mục của tệp, không có `/` ở cuối |
| `!!` | Một dấu `!` |

Hành động không có ký hiệu nào trong số này sẽ được thêm tên tệp vào cuối: `cp` trở thành `cp name`.

## Chọn nhóm

`Gray +` đánh dấu các tệp của bảng khớp với một [mặt nạ tệp](#mặt-nạ-tệp), và `Gray -` bỏ đánh dấu chúng. Chúng
cũng là *Chọn nhóm* và *Bỏ chọn nhóm* trong menu *Panel*.

![Hộp thoại Chọn, với một mặt nạ tệp và tùy chọn Mẫu loại trừ](shots/select-group.svg)

*Mẫu loại trừ* đảo ngược mặt nạ: các tệp không khớp với nó sẽ được đánh dấu hoặc bỏ đánh dấu.

## Thiết lập cột

`Alt+K`, hoặc *Panel > Thiết lập cột*, chọn những gì kiểu xem chi tiết hiển thị bên cạnh mỗi tên: *Kích thước*,
*Thuộc tính*, *Liên kết*, *Chủ sở hữu* và *Ngày*.

![Hộp thoại Thiết lập cột, với Kích thước và Ngày được đánh dấu chọn](shots/columns-setup.svg)

- *OK* hiển thị các cột được đánh dấu chọn.
- *Gọn* chỉ hiển thị tên.
- *Đầy đủ* hiển thị mọi cột trừ *Liên kết*.

Các cột mà một bảng mới bắt đầu với nằm trên trang [Cột](settings.md#cột) của cài đặt.

## Tìm tệp trùng

*Panel > Tìm tệp trùng* tìm bên dưới thư mục của bảng các tệp có cùng nội dung và liệt kê chúng trong bảng, như
một lần tìm kiếm.

![Hộp thoại Tìm tệp trùng: một mặt nạ tệp cho hình ảnh, kích thước tối thiểu, và Tìm trong thư mục con được đánh dấu chọn](shots/find-duplicates.svg)

- *Mẫu tệp* chọn những tệp được so sánh.
- *Cỡ tối thiểu* bỏ qua các tệp nhỏ hơn.
- *Tìm trong thư mục con* tìm cả trong các thư mục bên dưới.

Các nhóm lãng phí nhiều dung lượng nhất đứng đầu, và các tệp của một nhóm luôn ở cạnh nhau dù bảng được sắp xếp
theo gì. Không có gì được đánh dấu: hãy đánh dấu các bản sao bạn không muốn và xóa chúng bằng `F8`. Liên kết tượng
trưng bị bỏ qua, và hai tên liên kết cứng của cùng một tệp không được tính là trùng.

## Lệnh vào panel

`Alt+Y`, hoặc *Panel > Lệnh vào panel*, chạy một lệnh shell trong thư mục của bảng và liệt kê các tệp mà lệnh in
ra, mỗi dòng một tên tệp, làm danh sách của bảng. Nó dành cho các lệnh trả lời câu hỏi "những tệp nào?":

![Hộp thoại Lệnh vào panel với git ls-files --modified đã được gõ vào](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Một dòng lệnh bắt đầu bằng `|` làm điều tương tự mà không cần hộp thoại.

## Lịch sử thư mục

`Alt+BkSp`, hoặc *Panel > Lịch sử thư mục*, liệt kê các thư mục mà các bảng đã đến, mục gần nhất đứng đầu. *Đến*
mở thư mục dưới con trỏ trong bảng hoạt động, và *Xóa mục* gỡ nó khỏi danh sách.

![Hộp thoại Lịch sử thư mục: bảy thư mục, thư mục vào gần nhất đứng đầu, và các nút Đến, Xóa mục và Hủy](shots/directory-history.svg)

## Ghi nhớ một thư mục

*Panel > Ghi nhớ cho thư mục này* giữ thứ tự sắp xếp, kiểu xem và mặt nạ tệp mà bảng đang hiển thị, và dùng chúng
mỗi khi một bảng ở thư mục đó. *Cả các thư mục con* hiển thị mọi thư mục bên dưới theo cùng cách, trừ khi một thư
mục được ghi nhớ riêng cho nó.

*Danh sách thư mục đã nhớ* hiển thị các thư mục đã ghi nhớ. `Enter` đến một thư mục, và `Del` quên nó đi.
