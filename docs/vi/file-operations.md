# Thao tác với tệp

Sao chép, di chuyển, tạo liên kết, chia tệp và mã hóa đều làm việc trên vùng chọn: các tệp đã đánh dấu trong bảng
hoạt động, hoặc tệp dưới con trỏ khi không có tệp nào được đánh dấu. Phần lớn các thao tác này mở sẵn thư mục của
bảng kia làm nơi đặt kết quả.

## Sao chép và di chuyển

`F5` sao chép vùng chọn, còn `F6` đổi tên hoặc di chuyển nó. Cả hai mở cùng một hộp thoại: một dòng cho biết đích
đến, các chế độ sao chép và bốn tùy chọn.

![Hộp thoại Sao chép: nơi sao chép tới, cách xử lý các tệp đã có ở đó, và bốn tùy chọn](shots/copy.svg)

### Đích đến

Những gì bạn gõ trên dòng này quyết định việc sẽ xảy ra:

| Bạn gõ | Ý nghĩa |
|---|---|
| Một thư mục đã tồn tại, hoặc một tên kết thúc bằng `/` | Các tệp được đưa vào thư mục đó |
| Một tên có `*` hoặc `?` | Mỗi tệp được đổi tên theo mặt nạ đó, tại nơi nó được đưa tới |
| Một tên khác, khi chọn một tệp | Tên mới của tệp |
| Một tên khác, khi chọn nhiều tệp | Một thư mục sẽ được tạo ra để sao chép vào |

Mặt nạ được áp dụng riêng cho tên và cho phần mở rộng: `*.bak` cho mọi tệp phần mở rộng `bak`. Một mặt nạ không có
dấu chấm áp dụng cho toàn bộ tên, nên `*` giữ nguyên tên của từng tệp.

`F10`, hoặc nút *Cây*, chọn thư mục từ cây thư mục. `Down` trên dòng này mở lịch sử những nơi bạn đã sao chép tới
trước đây.

### Xử lý các tệp đã có ở đó

| Chế độ | Tác dụng |
|---|---|
| *Ghi đè mọi tệp đã có* | Thay thế chúng mà không hỏi |
| *Nối vào mọi tệp đã có* | Thêm từng tệp vào cuối tệp đã có |
| *Hỏi trước khi ghi đè* | Hỏi cho từng tệp. Câu trả lời có thể áp dụng cho tất cả các tệp còn lại |
| *Bỏ qua mọi tệp đã có* | Để nguyên chúng và sao chép các tệp khác |
| *Cập nhật tệp cũ* | Chỉ thay thế một tệp khi tệp đang được sao chép mới hơn |

Khi được hỏi, *Đổi tên* cho phép bạn đặt cho bản sao một tên khác.

### Tùy chọn

- *Kiểm tra dung lượng trống* dừng lại trước khi sao chép nếu nơi đích không đủ chỗ.
- *Giữ thuộc tính* giữ quyền, chủ sở hữu và thời gian trên các bản sao. Những gì không giữ được sẽ được báo lại;
  bản thân việc sao chép vẫn thành công.
- *Theo symlink* sao chép thứ mà liên kết trỏ tới, không phải bản thân liên kết.
- *Xóa tệp nguồn* xóa các tệp gốc sau khi đã sao chép, biến việc sao chép thành di chuyển.

Chế độ và các tùy chọn được ghi nhớ cho tới khi bạn thoát Navigator.

### Trong khi chạy

Hộp tiến độ hiển thị tốc độ và thời gian còn lại. *Chạy nền* đưa việc sao chép ra chạy nền để bạn tiếp tục làm
việc: một con số phần trăm xuất hiện trên thanh menu, và nhấp vào đó sẽ mang hộp thoại trở lại. Nếu việc sao chép
có câu hỏi trong lúc chạy nền, con số phần trăm hiện `?` và chờ bạn. *Dừng* hỏi trước khi bỏ dở việc sao chép.

Các tệp đã sao chép xong sẽ mất dấu đánh dấu; các tệp bị bỏ qua vẫn giữ.

`Ctrl+Z` hoàn tác việc sao chép; xem [Hoàn tác](#hoàn-tác).

## Tạo thư mục

`F7` tạo một thư mục trong bảng hoạt động. Gõ một đường dẫn như `a/b/c` để tạo mọi thư mục trên đường đi, hoặc
nhiều tên cách nhau bằng `;` để tạo nhiều thư mục.

![Hộp thoại Tạo thư mục, với một dòng cho tên](shots/make-directory.svg)

## Đổi tên nhanh

`Shift+F6`, hoặc *Tệp > Công cụ đổi tên > Đổi tên nhanh*, hỏi tên mới của tệp dưới con trỏ trong một hộp thoại
nhỏ. Lệnh này đổi tên một tệp tại chỗ; để di chuyển một tệp, hoặc đổi tên nhiều tệp theo mặt nạ, hãy dùng `F6`.

## Đổi tên hàng loạt

`Alt+A`, hoặc *Tệp > Công cụ đổi tên > Đổi tên hàng loạt*, đổi tên các tệp đã đánh dấu theo một mẫu. Danh sách ở
nửa dưới hiển thị mọi tên mới trước khi làm bất cứ điều gì, và dòng bên dưới cho biết lỗi khi một tên không dùng
được: tên rỗng, tên có chứa `/`, hai tệp được đặt cùng một tên, hoặc tên đã có tệp khác dùng.

![Hộp thoại Đổi tên hàng loạt: các mẫu, tìm và thay thế, tùy chọn, bộ đếm, và danh sách tên cũ và tên mới](shots/multi-rename.svg)

Một tên mới được tạo qua ba bước.

**Các mẫu.** *Mẫu tên* tạo phần tên và *Mẫu đuôi* tạo phần mở rộng. Văn bản được giữ nguyên, còn một ký hiệu giữ
chỗ trong ngoặc vuông được thay thế:

| Ký hiệu giữ chỗ | Thay cho |
|---|---|
| `[N]` | Tên cũ, không có phần mở rộng |
| `[N3]` | Ký tự thứ ba của nó |
| `[N2-5]` | Các ký tự từ thứ hai đến thứ năm |
| `[N2-]` | Từ ký tự thứ hai trở đi |
| `[N2,4]` | Bốn ký tự, bắt đầu từ ký tự thứ hai |
| `[N-3-]` | Ba ký tự cuối |
| `[E]` | Phần mở rộng cũ, cắt theo cùng các cách đó |
| `[P]` | Tên thư mục chứa tệp, cắt theo cùng các cách đó |
| `[C]` | Một bộ đếm, theo *Bộ đếm*, *Bước* và *Số chữ số* |
| `[C10+5:3]` | Một bộ đếm bắt đầu từ 10, bước 5 và có ba chữ số: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Ngày và giờ sửa đổi của tệp |
| `[[]` `[]]` | Một dấu `[` và một dấu `]` |

Mẫu đuôi để trống thì tên không có dấu chấm.

**Tìm và thay thế.** *Tìm* và *Thay bằng* làm việc trên toàn bộ tên mà các mẫu đã tạo ra.

- *Biểu thức chính quy* coi chuỗi tìm là một biểu thức chính quy; khi đó phần thay thế có thể dùng `\1` cho một
  nhóm.
- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường.
- *Chỉ khớp đầu tiên* chỉ thay một chỗ khớp trong mỗi tên, không phải tất cả.

**Chữ hoa, chữ thường.** *Giữ nguyên*, *thường*, *HOA*, *Viết Hoa Mỗi Từ* hoặc *Chỉ chữ đầu*.

*Dọn dẹp tên* sửa các tên trước ba bước trên: các byte không phải UTF-8 được đọc theo *Trang mã* bạn chọn, ký tự
điều khiển trở thành `_`, và các tên trong cùng một thư mục chỉ khác nhau ở chữ hoa, chữ thường sẽ được đánh số.

Một tệp có tên mới giống tên cũ thì được để nguyên. Các tên hoán đổi cho nhau giữa các tệp, `a` thành `b` và `b`
thành `a`, vẫn được đổi đúng.

### Các tên cần dọn dẹp

*Tệp > Công cụ đổi tên > Chọn tên hỏng* đánh dấu mọi tệp trong bảng có tên mà *Dọn dẹp tên* sẽ thay đổi: tên không
phải UTF-8 hợp lệ, tên viết ở dạng Unicode phân rã, tên có ký tự điều khiển, và các tên chỉ khác một tên khác ở
chữ hoa. Sau đó `Alt+A` với *Dọn dẹp tên* được chọn sẽ đổi tên chúng.

## Xóa

`F8`, hoặc `Del` khi dòng lệnh trống, xóa vùng chọn sau khi hỏi. `Shift+F8`, `Shift+Del` hoặc *Tệp > Xóa một
tệp* xóa tệp dưới con trỏ, bất kể tệp nào đang được đánh dấu.

![Hộp thoại Xóa hỏi có xóa một tệp hay không, với tùy chọn Xóa đệ quy](shots/erase.svg)

- *Xóa đệ quy* xóa các thư mục cùng mọi thứ bên trong mà không hỏi từng cái.
- *Chuyển vào Thùng rác* được hiển thị khi [Thùng rác](drives.md#thùng-rác) đang được dùng. Nếu bỏ chọn, các tệp
  bị xóa vĩnh viễn.

Khi không có *Xóa đệ quy*, bạn sẽ được hỏi về một thư mục không rỗng, và về các tệp bạn không có quyền ghi; mỗi
câu hỏi có thể được trả lời cho tất cả các trường hợp còn lại. Những câu hỏi nào được đặt ra được cài đặt ở trang
[Xác nhận](settings.md#xác-nhận) trong phần cài đặt.

Một lần xóa lâu có thể được đưa ra chạy nền, giống như sao chép.

## Hoàn tác

`Ctrl+Z`, hoặc *Tệp > Hoàn tác thao tác tệp*, hoàn tác thao tác tệp gần nhất, và nhấn lần nữa thì hoàn tác thao
tác trước đó, tối đa năm mươi thao tác. Lệnh này cho biết việc sắp làm và hỏi trước.

| Thao tác | Hoàn tác làm gì |
|---|---|
| Sao chép, `F5` hoặc dán | Gỡ bỏ những gì việc sao chép đã tạo ra, nhưng chỉ những tệp chưa bị thay đổi kể từ đó: vào Thùng rác trên đĩa, xóa vĩnh viễn ở nơi khác |
| Di chuyển, `F6` hoặc cắt rồi dán | Di chuyển các tệp trở lại |
| Đổi tên, `F6`, `Alt+F6`, `Shift+F6` hoặc `Alt+A` | Trả lại các tên cũ |
| Xóa vào [Thùng rác](drives.md#thùng-rác) | Khôi phục các tệp từ Thùng rác |
| Thư mục mới tạo bằng `F7` | Gỡ bỏ nó, nếu nó vẫn còn rỗng |

Một tệp đã bị thay thế khi sao chép hoặc di chuyển thì mất vĩnh viễn, và câu hỏi cho biết có bao nhiêu tệp như
vậy. Không thể hoàn tác việc xóa vĩnh viễn, thuộc tính và liên kết, cũng như việc sao chép hay di chuyển vào hoặc
ra khỏi một tệp nén. Danh sách thao tác tồn tại cho tới khi Navigator thoát và được dùng chung cho mọi cửa sổ trình
quản lý tệp. Khi dòng lệnh đang có văn bản, `Ctrl+Z` được dành cho dòng lệnh.

## Thuộc tính tệp

`Alt+E` thay đổi thuộc tính của vùng chọn. Chỉ những gì bạn thay đổi mới được áp dụng, nên các tệp khác nhau ở
những điểm khác vẫn giữ sự khác biệt đó. *Đệ quy* áp dụng thay đổi cho cả mọi thứ bên trong các thư mục.

![Hộp thoại Thuộc tính tệp ở trang Chế độ: các bit quyền, chế độ dạng bát phân, người dùng, nhóm và ngày](shots/file-attributes.svg)

- *Chế độ* chứa các quyền: một lưới đọc, ghi và thực thi cho chủ sở hữu, nhóm và những người khác, cùng giá trị đó
  dưới dạng số bát phân, chủ sở hữu và nhóm, và ngày giờ. Trong lưới, `R`, `W` và `X` chọn cả một hàng.
- *ACL* liệt kê các mục kiểm soát truy cập ngoài chế độ, và thêm, sửa, gỡ bỏ chúng.
- *Xattr* liệt kê các thuộc tính mở rộng.
- *Cờ* chứa các cờ của hệ thống tệp, như immutable (không thay đổi được) và append-only (chỉ nối thêm).

Một ô hiển thị `?` nghĩa là các tệp khác nhau ở đó; hãy để nguyên nó để giữ mỗi tệp như hiện có.

### Các mục ACL

*Thêm* và *Sửa* trên trang *ACL* mở một mục. *Loại* cho biết mục đó chỉ một người dùng hay một nhóm, *Tên* chọn
người dùng hay nhóm nào, và *Quyền* gồm *Đọc*, *Ghi* và *Chạy*. *Mặc định, tệp mới kế thừa* biến nó thành một mục
mặc định của thư mục: những gì được tạo bên trong thư mục sẽ kế thừa nó.

### Thuộc tính mở rộng

*Thêm* và *Sửa* trên trang *Xattr* mở một thuộc tính, gồm *Tên* và *Giá trị* của nó. Một giá trị là văn bản, hoặc
`0x` theo sau là các chữ số thập lục phân, hoặc `0s` theo sau là base64. Đặt giá trị trong dấu nháy thì nó được
giữ là văn bản.

## Liên kết

`Shift+F5` tạo liên kết tới vùng chọn trong thư mục bạn chỉ định.

![Hộp thoại Tạo liên kết: nơi đặt liên kết, tượng trưng hay cứng, và tùy chọn Liên kết tương đối](shots/links.svg)

- *Liên kết tượng trưng* tạo một tệp nhỏ chứa đường dẫn của tệp gốc. Nó có thể trỏ tới một thư mục, và tới một
  đĩa khác.
- *Liên kết cứng* cho một tệp thêm một tên thứ hai. Nó chỉ dùng được cho tệp, và chỉ trên cùng một hệ thống tệp.
- *Liên kết tương đối* ghi đường dẫn tương đối so với liên kết, nhờ đó có thể di chuyển liên kết và tệp gốc cùng
  nhau. Tùy chọn này chỉ áp dụng cho liên kết tượng trưng.

*Tệp > Liên kết* có thêm: sửa nơi một liên kết trỏ tới, chuyển liên kết thành tương đối hoặc tuyệt đối, đánh dấu
các liên kết hỏng, và hiển thị mọi tên mà một tệp có liên kết cứng mang.

### Thay đổi nơi liên kết trỏ tới

*Tệp > Liên kết > Sửa đích liên kết* thay đổi các liên kết tượng trưng đã chọn.

- Khi chọn một liên kết, một dòng chứa đích của nó để bạn sửa. *Liên kết tương đối* ghi đích mới dưới dạng tương
  đối so với liên kết.
- Khi chọn nhiều liên kết, *Tìm* và *Thay bằng* thay đổi cùng một phần trong mọi đích, đúng như điều cần khi một
  cây thư mục đã bị di chuyển.

*Chuyển thành tương đối* và *Chuyển thành tuyệt đối* ghi lại đích của từng liên kết đã chọn theo cách còn lại, vẫn
trỏ tới cùng tệp đó. *Chọn liên kết hỏng* đánh dấu mọi liên kết trong bảng không trỏ tới đâu cả: những liên kết
được đánh dấu `!` trong danh sách khi danh sách không hiển thị biểu tượng.

### Mọi tên của một tệp

Một tệp có liên kết cứng có nhiều tên, có thể ở các thư mục khác nhau. *Tệp > Liên kết > Hiện liên kết cứng* tìm
mọi tên mà tệp dưới con trỏ có trên hệ thống tệp của nó và liệt kê chúng trong bảng, như
[Tìm tệp](panels.md#tìm-tệp) liệt kê những gì nó tìm thấy; `Enter` trên `..` quay lại. Các thư mục bạn không có
quyền đọc bị bỏ qua, nên số tên tìm được có thể ít hơn số tên tệp thực có. Cột *Liên kết* của chế độ xem chi tiết
cho biết một tệp có bao nhiêu tên.

## Chia và ghép

*Tệp > Chia/ghép* làm việc trên tệp dưới con trỏ, và tên của tệp quyết định lệnh sẽ làm việc nào trong hai việc.

### Chia

Bất kỳ tệp thông thường nào cũng được chia thành các phần tên `NAME.001`, `NAME.002` và cứ thế, trong thư mục bạn
chỉ định.

![Hộp thoại Chia tệp: nơi đặt các phần, kích thước một phần, và tùy chọn tệp checksum](shots/split.svg)

- *Cỡ mỗi phần* là kích thước của mỗi phần: một số byte, hoặc một số theo sau là `K`, `M` hoặc `G`, như `100M`
  hoặc `1.44M`.
- *Ghi tệp checksum (.crc)* ghi thêm `NAME.crc`, chứa tên, kích thước và tổng kiểm tra của tệp. Nhờ nó, tệp ghép
  lại có thể được kiểm tra.

Một tệp không lớn hơn một phần thì không bị chia. Total Commander, Double Commander và 7-Zip có thể ghép các phần
này.

### Ghép

Trên một phần (`NAME.001`) hoặc trên tệp `NAME.crc` của một bộ, lệnh này ghép tệp lại trong thư mục bạn chỉ định.
Nó đọc các phần theo thứ tự cho tới khi thiếu một phần. Khi có tệp `.crc`, nó còn kiểm tra kết quả; nếu tổng kiểm
tra không khớp, tệp vẫn được giữ và bạn được thông báo.

## Mã hóa và giải mã UU

Mã hóa UU biến bất kỳ tệp nào thành văn bản thuần, có thể gửi tới những nơi chỉ cho phép văn bản.

### Mã hóa

`Ctrl+F7` mã hóa tệp dưới con trỏ thành `NAME.uue`. Một tệp lớn được ghi thành nhiều phần, mỗi phần một tệp.

![Hộp thoại Mã hóa UU: tệp sẽ ghi, các tiền tố, mức tổng kiểm tra, số dòng mỗi phần và ký tự xuống dòng](shots/uu-encode.svg)

- *Tiền tố* thêm các dòng trước dữ liệu: ngày giờ của tệp, bảng ký tự đã dùng, và số liệu thống kê.
- *Mức tổng kiểm tra* thêm các tổng kiểm tra để có thể phát hiện hư hỏng khi giải mã: không có, cho toàn bộ tệp,
  cho từng phần, cho từng dòng, hoặc loại 64 bit.
- *Số dòng mỗi phần* là số dòng dữ liệu trong một phần.
- *Định dạng tệp* chọn cách kết thúc dòng: như trên DOS, hoặc như trên UNIX.

### Giải mã

`Ctrl+F8` giải mã tệp dưới con trỏ vào thư mục bạn chỉ định. Một tệp có thể chứa nhiều tệp đã mã hóa và các phần
của chúng theo bất kỳ thứ tự nào.

- *Kiểm tra tệp đã có* hỏi trước khi thay thế một tệp đã có ở đó.
- *Hiện thông báo lỗi* hiển thị từng lỗi tìm thấy trong dữ liệu.
- *Lưu tệp hỏng* vẫn ghi tệp ngay cả khi dữ liệu của nó bị hư hỏng.

## Tổng kiểm tra

Một danh sách tổng kiểm tra chứa giá trị băm của từng tệp, để sau này có thể kiểm tra các tệp có bị hư hỏng hay
thay đổi không.

![Hộp thoại Tính tổng kiểm tra: năm thuật toán, một danh sách chung hoặc mỗi tệp một danh sách, và tên danh sách](shots/checksums.svg)

*Tệp > Mã hóa > Tổng kiểm tra > Tính* băm các tệp đã đánh dấu, và mọi thứ bên trong một thư mục đã đánh dấu.

- *Thuật toán* là *MD5*, *SHA-1*, *SHA-256*, *SHA-512* hoặc *BLAKE2b*.
- *Một danh sách cho mọi tệp* ghi một danh sách, với tên ghi trên dòng *Tệp danh sách*. *Mỗi tệp một danh sách*
  ghi một danh sách bên cạnh mỗi tệp.

*Xác minh* đọc các danh sách đã đánh dấu, hoặc danh sách dưới con trỏ, băm lại các tệp mà chúng nêu tên và báo có
bao nhiêu tệp khớp. Các tệp không khớp, hoặc bị thiếu, được liệt kê dưới *Vấn đề*.

Các danh sách này chính là loại mà `md5sum`, `sha256sum` và các lệnh tương tự ghi và kiểm tra, nên bên nào cũng
có thể xác minh danh sách của bên kia. Thuật toán của một danh sách được nhận ra qua tên của nó, như `.sha256sum`,
`.sha256` hoặc `SHA256SUMS`, và nếu không thì qua độ dài của các giá trị băm.

## Mật mã

*Tệp > Mã hóa > Mật mã* mã hóa và giải mã tệp bằng GnuPG (`gpg`) hoặc `age`. Một chương trình chưa được cài đặt
sẽ bị làm mờ.

![Hộp thoại Mã hóa tệp: chương trình, cụm mật khẩu hoặc khóa của người nhận, và hai tùy chọn](shots/encryption.svg)

*Mã hóa* làm việc trên các tệp đã đánh dấu, và mọi thứ bên trong một thư mục đã đánh dấu. Mỗi tệp được ghi ngay
bên cạnh chính nó dưới tên `NAME.gpg` hoặc `NAME.age`.

- *Chương trình* là *GnuPG (gpg)* hoặc *age*.
- *Mã hóa theo* một *Cụm mật khẩu*, gõ hai lần, hoặc theo *Khóa người nhận*. Các người nhận cách nhau bằng dấu
  cách: ID khóa hoặc dấu vân tay đối với gpg, khóa hoặc tệp khóa đối với age. *Khóa* chọn từ các khóa của gpg.
- *ASCII armor* ghi các tệp đã mã hóa dưới dạng văn bản; gpg đặt tên chúng là `NAME.asc`.
- *Xóa bản gốc* gỡ bỏ từng tệp khi bản mã hóa của nó đã được ghi.

*Giải mã* làm việc trên các tệp mã hóa đã đánh dấu, hoặc tệp dưới con trỏ, và ghi từng tệp trở lại bên cạnh chính
nó, với tên bỏ phần đuôi. Cụm mật khẩu chỉ được hỏi khi một tệp cần nó, và chỉ một lần cho tất cả.

## Chuyển đổi văn bản

*Tệp > Mã hóa > Chuyển đổi văn bản* ghi lại các tệp văn bản đã đánh dấu, hoặc tệp dưới con trỏ, theo một bảng mã
khác hoặc với ký tự xuống dòng khác. Mỗi tệp được thay đổi tại chỗ.

![Hộp thoại Chuyển đổi tệp văn bản: bảng mã để ghi, cách đọc các tệp khác, và ký tự xuống dòng](shots/convert-text.svg)

- *Bảng mã* là bảng mã dùng để ghi các tệp.
- *Đọc tệp non-UTF-8 theo* là bảng mã được giả định cho một tệp không phải UTF-8 và không có dấu thứ tự byte (BOM).
  Nếu không chọn bảng mã nào, tệp như vậy được để nguyên.
- *Ký tự xuống dòng*: *Giữ như từng dòng*, *LF (Unix)*, *CRLF (DOS, Windows)* hoặc *CR (Mac cũ)*.
- *Giữ thời gian tệp* trả lại cho mỗi tệp được ghi lại thời gian mà nó đã có.

Một tệp trông như tệp nhị phân, một tệp có văn bản mà bảng mã đã chọn không ghi được, và một tệp rất lớn được để
nguyên, và bạn được cho biết lý do. Một tệp mà kết quả không thay đổi thì không được ghi.

## Mở bằng

*Tệp > Mở bằng* mở tệp dưới con trỏ bằng một trong các ứng dụng của desktop, chọn từ danh sách các ứng dụng xử lý
được loại tệp đó, ứng dụng thường dùng đứng đầu.

- *Ứng dụng khác* liệt kê mọi ứng dụng khác đã được cài đặt.
- *Đặt làm mặc định* chọn ứng dụng mà loại tệp này sẽ mở bằng từ nay về sau, và không mở gì cả.
- *Lệnh* hỏi một dòng lệnh của riêng bạn. `!.!` trong đó thay cho tệp; nếu không có nó, tên tệp được thêm vào
  cuối. Lệnh chạy trong bảng điều khiển (console), và mỗi phần mở rộng giữ một lịch sử các lệnh đã dùng.

Tính năng này cần lệnh `gio` của desktop hoặc các công cụ của KDE; xem *Tích hợp desktop* trên trang
[Kết nối](settings.md#kết-nối) trong phần cài đặt. Một tệp trên máy chủ được tải về trước. Những gì một ứng
dụng thay đổi không được gửi trở lại; những gì một *Lệnh* thay đổi thì có, khi lệnh kết thúc.

`Enter` trên một tệp không có mục nào trong `extensions.ini` nhận cũng mở nó bằng ứng dụng của desktop, khi *Chuyển
tệp khác cho desktop* được chọn trên trang [Panel tệp](settings.md#panel-tệp).

## In

`Ctrl+F9`, hoặc *Tệp > In*, in các tệp đã chọn sau khi hỏi. Chúng được gửi tới máy in của hệ thống qua `lp`, hoặc
`lpr` khi không có `lp`, các lệnh này in trên `$PRINTER` hoặc máy in mặc định. Các thư mục bị bỏ qua, và mỗi tệp
được bỏ đánh dấu khi đã được gửi tới máy in. Trình soạn thảo in văn bản của nó bằng `F8`.
