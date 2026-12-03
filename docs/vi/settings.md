# Cài đặt

*Tùy chọn > Cài đặt* chứa mọi cài đặt trên mười lăm trang. `Ctrl+PgUp` và `Ctrl+PgDn` chuyển trang; các mục
trong *Tùy chọn > Cấu hình* và *Tùy chọn > Trình quản lý tệp* mở hộp thoại ngay tại trang của chúng. Để chuột dừng
trên một tùy chọn sẽ hiện mô tả tác dụng của nó.

*OK* áp dụng các thay đổi ngay và ghi chúng vào `navigator.ini`. *Hủy* bỏ chúng đi.

![Hộp thoại Cài đặt ở trang Xác nhận, các thẻ của các trang nằm dọc phía trên](shots/settings.svg)

## Hệ thống

![Hộp thoại Cài đặt ở trang Hệ thống: các tùy chọn, thư mục tạm, cách xử lý khi có lỗi bất ngờ, báo treo và quyền root](shots/settings-system.svg)

- *Trình soạn thảo tích hợp* và *Trình xem tích hợp*: `F4` và `F3` dùng trình soạn thảo và trình xem riêng của
  Navigator. Khi tắt, chúng chạy chương trình được đặt trong `$EDITOR` và `$PAGER`.
- *Dùng bộ nhớ tạm hệ thống*: sao chép vào và dán từ bộ nhớ tạm (clipboard) của màn hình nền. Khi tắt, Navigator
  giữ một bộ nhớ tạm riêng.
- *Hiện tệp ẩn*: một bảng mới hiện các tệp ẩn. `Ctrl+H` bật/tắt cho từng bảng.
- *Đồng bộ sau khi chép*: mỗi tệp đã chép được ghi hẳn xuống đĩa trước khi được tính là xong.
- *Dùng terminal tích hợp*: `Ctrl+O` hiện bảng điều khiển (console) bên trong Navigator. Khi tắt, nó trao toàn bộ
  terminal cho shell.
- *Cửa sổ lệnh phóng to* và *Cửa sổ lệnh modal*: cách mở một lệnh chạy trong cửa sổ riêng.
- *Thư mục tạm*: nơi đặt các tệp tạm. Để trống nghĩa là `$TMPDIR`.
- *Lỗi bất ngờ*: một lỗi không lường trước hoặc hiện thông báo kèm chi tiết, hoặc thoát Navigator và in chi tiết
  ra.
- *Báo treo sau*: số giây Navigator có thể ngừng phản hồi trước khi lý do được ghi vào `errors.log`.
- *Quyền root*: cách làm lại với quyền root một bước đã bị từ chối quyền: qua `sudo`, qua `pkexec`, hoặc không bao
  giờ.
- *Giữ root khi nhàn rỗi*: số phút quyền root còn mở sau lần dùng cuối. Xem
  [Làm việc với quyền root](as-root.md).

## Khởi động

![Hộp thoại Cài đặt ở trang Khởi động: các tùy chọn khi khởi động và khi tắt](shots/settings-startup.svg)

- *Tự chạy menu người dùng*: menu người dùng (`F2`) mở ra khi Navigator khởi động.
- *Xóa lịch sử*: các mục lịch sử không được ghim sẽ bị xóa mỗi lần khởi động.
- *Thoát sau một giờ không hoạt động*: Navigator thoát sau một giờ không có phím bấm hay cú nhấp chuột nào.
- *Tự lưu desktop*: các cửa sổ được lưu khi bạn thoát và được đặt lại ở lần khởi động sau.
- *Giữ thư mục*: bảng hoạt động giữ thư mục của nó sau một lệnh, và trong màn hình nền được khôi phục.

## Giao diện

![Hộp thoại Cài đặt ở trang Giao diện: các tùy chọn màn hình, cỡ lịch sử và độ trễ chú giải, cùng ngôn ngữ, màu sắc, ký hiệu, dấu chọn, hướng chữ, thẻ và dải cửa sổ](shots/settings-interface.svg)

- *Đồng hồ*, *Ẩn thanh menu*, *Ẩn dòng trạng thái*: đồng hồ trên thanh menu, bản thân thanh menu cho đến khi nhấn
  `F10`, và thanh phím ở dòng dưới cùng.
- *ESC hiện màn hình người dùng*: `Esc` trên dòng lệnh trống hiện bảng điều khiển cho đến phím tiếp theo.
- *Ẩn dòng lệnh* và *Tự ẩn dòng lệnh*: ẩn dòng lệnh luôn luôn, hoặc khi nó trống.
- *Con trỏ khối khi chèn*: con trỏ dạng khối trên dòng lệnh.
- *Lưu vị trí soạn thảo* và *Lưu vị trí xem*: một tệp được mở lại trong cửa sổ, và tại vị trí, mà nó đã được để
  lại.
- *Theo dõi lịch sử sửa*, *Theo dõi lịch sử xem*, *Theo dõi thư mục*: giữ các danh sách mà `Alt+PgUp`,
  `Alt+PgDn` và `Alt+Backspace` hiện ra.
- *Cỡ lịch sử*: số mục mỗi danh sách lịch sử giữ lại.
- *Độ trễ chú giải (ms)*: thời gian chuột dừng lại trước khi chú giải hiện ra; 0 là không hiện.
- *Ngôn ngữ*: ngôn ngữ của các nhãn và thông báo.
- *Màu sắc*: số màu gửi tới terminal.
- *Ký hiệu*: những ký tự được cho là có trong phông chữ của terminal: ASCII thuần, Unicode, hoặc các biểu tượng của
  một Nerd Font.
- *Làm mờ sau hộp thoại*: những gì nằm sau một hộp thoại được vẽ mờ đi.
- *Dấu chọn*: cách vẽ hộp kiểm và nút chọn.
- *Hướng chữ*: trái sang phải, phải sang trái, hoặc theo chiều đọc của ngôn ngữ.
- *Thẻ cài đặt*: nơi hộp thoại này hiện các thẻ của nó.
- *Dải cửa sổ*: có liệt kê các cửa sổ đang mở trên thanh menu hay không, theo số hay kèm tiêu đề.

## Xác nhận

Mỗi hộp kiểm khiến Navigator hỏi trước khi thực hiện: xóa một tệp, xóa nhiều tệp, xóa một thư mục không trống, xóa
tệp chỉ đọc, tạo thư mục mà một lần chép chỉ định, kéo và thả, thoát, lưu trong trình soạn thảo, xóa một dấu trang,
và đóng một cửa sổ lệnh có lệnh vẫn đang chạy.

## Bảo vệ màn hình

![Hộp thoại Cài đặt ở trang Bảo vệ MH: các trình bảo vệ màn hình đã chọn và có sẵn, cùng thời gian trước khi một trình bắt đầu](shots/settings-savers.svg)

Trình bảo vệ màn hình chiếm lấy màn hình sau một khoảng thời gian không có phím bấm hay cú nhấp chuột nào.

- Các trình trong *Đã chọn* thay phiên nhau. *Thêm* chuyển một trình từ *Có sẵn* sang, và *Bỏ* lấy nó ra.
- *Giờ* là thời gian chờ, hoặc *Không bao giờ*.
- *Gọi bằng chuột*: đưa con trỏ chuột vào góc trên bên phải sẽ khởi động một trình bảo vệ ngay; khi con trỏ ở góc
  dưới bên phải thì không trình nào khởi động.

## Quốc gia

![Hộp thoại Cài đặt ở trang Quốc gia: định dạng ngày, giờ, ngày đầu tuần, lịch và một ví dụ](shots/settings-country.svg)

- *Định dạng ngày*: thứ tự viết ngày tháng, hoặc *Tùy chỉnh* với định dạng được viết ra trên dòng *Định dạng
  riêng*.
- *Giờ*: đồng hồ 12 giờ hoặc 24 giờ.
- *Tuần bắt đầu*: ngày đầu tiên của tuần trong các lịch.
- *Hệ lịch* và *Kiểu xem lịch*: lịch nào được cửa sổ Lịch hiện, và nó có đứng cạnh lịch Gregory hay không.

*Ví dụ* hiện một ngày giờ được viết theo lựa chọn.

## Soạn thảo/Xem

![Hộp thoại Cài đặt ở trang Soạn thảo/Xem: các tùy chọn của trình soạn thảo, của trình xem, lề, cỡ tab, kiểu xuống dòng và bảng mã dự phòng](shots/settings-editor-viewer.svg)

Những gì một cửa sổ soạn thảo hoặc cửa sổ xem mới bắt đầu với. Phần lớn tùy chọn của trình soạn thảo có thể được
bật/tắt cho một cửa sổ từ menu *Tùy chọn* của nó.

Tùy chọn của trình soạn thảo:

- *Tạo tệp backup (.bak)*: lưu bằng `F2` sẽ giữ tệp cũ dưới tên `NAME.bak`.
- *Backspace thụt ra*: `Backspace` trong phần khoảng trắng đầu dòng lùi về mức thụt lề của một dòng phía trên.
- *Tự đóng ngoặc*: gõ `(`, `{` hoặc `[` cũng gõ luôn dấu đóng tương ứng.
- *Tự động thụt lề*: `Enter` thụt lề dòng mới giống dòng phía trên.
- *Tự động xuống dòng* và *Căn đều khi xuống dòng*: một dòng gõ quá lề phải sẽ được ngắt xuống, và dòng còn lại
  phía trên được giãn ra tới lề.
- *Khối dọc*: khối được đánh dấu theo cột.
- *Điền tối ưu*: các khoảng trắng chạm tới một điểm dừng tab được ghi thành một ký tự tab.
- *Tô sáng dòng* và *Tô sáng cột*: dòng và cột của con trỏ được tô sáng.
- *Khối giữ lại*: khối vẫn được đánh dấu khi con trỏ di chuyển. *Ghi đè khối*, khi tùy chọn đó tắt: gõ và dán sẽ
  thay thế khối.
- *Khóa tệp*: trình soạn thảo giữ một khóa trên tệp của nó mà các chương trình khác có thể thấy.
- *Phím Tab chèn tab*: `Tab` chèn một ký tự tab, không phải các dấu cách.
- *Số dòng*: các dòng được đánh số dọc bên trái.
- *Máy chủ ngôn ngữ*: một trình soạn thảo mới mở văn bản của nó trên [máy chủ ngôn ngữ](editor.md#máy-chủ-ngôn-ngữ)
  mà `lsp.ini` chỉ định cho nó. Mặc định tắt, vì nó khởi chạy một chương trình.
- *Dải tùy chọn*: khung dưới hiện các tùy chọn của cửa sổ, và một cú nhấp sẽ bật/tắt một tùy chọn.

Tùy chọn của trình xem: *Chế độ hex* mở tệp ở dạng hex, *Ngắt dòng* ngắt các dòng dài, và *Dải tùy chọn* giống như
của trình soạn thảo.

- *Lề trái*, *Lề phải*, *Đoạn văn*: các lề dùng cho [định dạng đoạn văn](editor.md#lề).
- *Cỡ tab*: độ rộng của một tab.
- *Xuống dòng*: kiểu kết thúc dòng mà một tệp mới được gán.
- *Bảng mã dự phòng*: bảng mã trình soạn thảo dùng để đọc một tệp không phải UTF-8.

## Kiểu xem

![Hộp thoại Cài đặt ở trang Kiểu xem: mỗi loại tệp mà F3 hiện theo cách riêng, với một hộp kiểm để bật/tắt và các mặt nạ tệp của nó](shots/settings-viewer-types.svg)

Những tệp mà `F3` hiện ở dạng khác văn bản của chúng: Markdown, reStructuredText và HTML như một trang, PDF dưới
dạng văn bản của nó, hình ảnh như hình ảnh, CSV và TSV như một bảng, và các tệp có cấu trúc (JSON, YAML, TOML, XML)
như một cây. Mỗi loại có một hộp kiểm để bật nó và một dòng [mặt nạ tệp](panels.md#mặt-nạ-tệp) cho biết nó áp dụng
cho những tệp nào. *Cơ sở dữ liệu SQLite* là mặt nạ cho các tệp được mở như một cơ sở dữ liệu.

## Panel tệp

![Hộp thoại Cài đặt ở trang Panel tệp: các tùy chọn hành vi và hiển thị của bảng, nút phải, và việc ghi nhớ cài đặt thư mục](shots/settings-file-manager.svg)

Hành vi:

- *Tự đổi thư mục*: bảng đi theo con trỏ trong cây thư mục bên cạnh.
- *Kéo và thả từ các cột*: có thể kéo tệp ra khỏi bảng bằng chuột.
- *Bíp sau khi chép*: chuông của terminal kêu khi một lần chép kết thúc.
- *ENTER mở tệp nén*: `Enter` trên một tệp nén sẽ đi vào bên trong nó như một thư mục.
- *ENTER gắn ảnh đĩa*: `Enter` trên một tệp `.iso` hoặc `.img` sẽ gắn (mount) và mở nó.
- *SPACE bật/tắt chọn*, *DEL xóa tệp*, *BS - lên thư mục cha*: các phím này tác động lên bảng khi dòng lệnh
  trống.
- *Dùng phím ←/→*: các phím mũi tên, `Home` và `End` sửa một dòng lệnh đang có chữ. Khi tắt, chúng làm vậy cùng với
  `Shift`.
- *Tự làm mới panel*: bảng đọc lại thư mục của nó khi thư mục thay đổi trên đĩa.
- *F8 chuyển vào Thùng rác*: `F8` chuyển tệp vào Thùng rác thay vì xóa chúng.
- *Chuyển tệp khác cho desktop*: `Enter` trên một tệp chưa được gán chương trình nào sẽ mở nó trong ứng dụng của
  màn hình nền.
- *Quay về vị trí con trỏ cũ*: khi quay lại một thư mục, con trỏ được đặt ở chỗ nó đã được để lại.
- *Độ rộng cột Miller*: độ rộng của một cột trong chế độ xem Miller.

Hiển thị:

- *Tiêu đề cột*: một hàng tiêu đề phía trên các cột.
- *Vạch chia thông tin*: một đường kẻ phía trên các dòng tổng dưới danh sách.
- *Ký tự đánh dấu* và *Dấu*: một tệp đã đánh dấu được ghi bằng một ký hiệu, và ký hiệu đó là gì.
- *Dòng đích liên kết*: một dòng dưới bảng cho biết một liên kết tượng trưng trỏ tới đâu.
- *Cờ tùy chọn*: khung dưới hiện các tùy chọn của bảng, và một cú nhấp sẽ bật/tắt một tùy chọn.
- *Trạng thái git*: trong một cây làm việc git, trạng thái của từng tệp, và nhánh trên tiêu đề.

*Nút phải* chọn việc nút chuột phải làm trong một bảng: mở menu ngữ cảnh, hoặc đánh dấu tệp.
*Ghi nhớ cài đặt thư mục* chọn những thư mục nào giữ thứ tự sắp xếp, kiểu xem, các cột và mặt nạ tệp riêng.

## Panel thông tin

![Hộp thoại Cài đặt ở trang Panel thông tin: các dòng mà bảng thông tin hiện, tất cả đều được chọn](shots/settings-drive-info.svg)

Những dòng mà bảng thông tin (`Ctrl+L`) hiện: tên thư mục, các tổng của nó, tệp dưới con trỏ, chi tiết đa phương
tiện, kích thước của phân vùng (volume), dung lượng trống và nhãn, bộ nhớ của máy, và tệp thông tin của thư mục.

## Mặc định panel

![Hộp thoại Cài đặt ở trang Mặc định panel: thứ tự sắp xếp, các dòng dưới danh sách, bảng trái và chế độ bảng](shots/settings-panel-defaults.svg)

Các bảng của một trình quản lý tệp mới bắt đầu như thế nào.

- *Sắp xếp theo* và *Thứ tự đảo ngược*: thứ tự liệt kê các tệp.
- *Dung lượng thư mục*: kích thước của mỗi thư mục được tính và hiện ra.
- *Tệp hiện tại*, *Tệp đã chọn*, *Tổng*, *Dung lượng trống*: các dòng dưới danh sách.
- *Tô sáng tệp*: các tệp được tô màu theo loại.
- *Tệp thực thi trước* và *Tệp nén trước*: những tệp đó được liệt kê trước các tệp khác.
- *Panel trái của Trình quản lý mới*: một bảng tệp, bảng thông tin, một cây thư mục, hoặc không có gì.
- *Chế độ panel*: chế độ xem đơn giản, chi tiết hoặc danh sách.

## Cột

![Hộp thoại Cài đặt ở trang Cột: các cột cho đĩa, cho kết quả tìm tệp và cho tệp nén](shots/settings-column-defaults.svg)

Những cột mà một bảng hiện trong chế độ xem chi tiết, đặt riêng cho ba loại danh sách. `Alt+K` thay đổi chúng cho
một bảng; xem [Thiết lập cột](panels.md#thiết-lập-cột).

- *Ổ đĩa*: một thư mục trên đĩa hoặc trên máy chủ. Các cột là *Kích thước*, *Thuộc tính*, *Liên kết* (tệp có bao
  nhiêu tên), *Chủ sở hữu* và *Ngày*.
- *Tìm tệp*: danh sách mà [Tìm tệp](panels.md#tìm-tệp) điền vào một bảng. Cũng các cột như vậy.
- *Tệp nén*: bên trong một tệp nén. *Kích thước gốc*, *Kích thước nén*, *Tỉ lệ* (mức độ nén), *Thuộc tính*,
  *Chủ sở hữu* và *Ngày*.

## Tô sáng

![Hộp thoại Cài đặt ở trang Tô sáng: các mặt nạ tệp của năm nhóm mà các bảng tô màu](shots/settings-highlight-groups.svg)

Các [mặt nạ tệp](panels.md#mặt-nạ-tệp) của năm nhóm mà các bảng tô màu: *Hình ảnh*, *Audio và video*, *Tài liệu*,
*Mã nguồn* và *Tệp tạm*. Một tệp khớp với mặt nạ của một nhóm được liệt kê bằng màu của nhóm đó khi *Tô sáng tệp*
được chọn cho bảng. Bản thân các màu thuộc về chủ đề, được thay đổi trong *Tùy chọn > Màu sắc*
([Màu sắc](customizing.md#màu-sắc)).

Các nhóm này tô màu tên trong các bảng; còn màu của văn bản bên trong một tệp trong trình xem và trình soạn thảo
được đặt trong `highlight.ini` ([Tô sáng cú pháp](editor.md#tô-sáng-cú-pháp)).

## Kết nối

![Hộp thoại Cài đặt ở trang Kết nối: thời gian của các kết nối, tệp đã tải về, tích hợp desktop, tùy chọn ssh và thông báo](shots/settings-remote.svg)

- *Keep-alive mỗi*: tần suất gửi một thông điệp để giữ kết nối tới máy chủ luôn mở.
- *Chờ kết nối*: thời gian chờ máy chủ trả lời.
- *Đóng kết nối nhàn rỗi*: thời gian một kết nối không được dùng vẫn còn mở.
- *Tìm thay đổi mỗi*: tần suất kiểm tra thư mục trên máy chủ xem có thay đổi không.
- *Tệp đã tải mà chương trình sửa được gửi lại*: một tệp như vậy có được tải lên lại hay không: sau khi hỏi, luôn
  luôn, hoặc không bao giờ.
- *Tích hợp desktop*: dịch vụ của màn hình nền nào được dùng cho phân vùng, kết nối và mở tệp.
- *Tùy chọn ssh của shell từ xa*: các từ được thêm vào lệnh `ssh` của mọi shell từ xa.
- *Báo khi thao tác dài kết thúc mà không ai xem*: cách báo cho màn hình nền biết một thao tác dài đã kết thúc trong
  khi terminal đang ở chế độ nền.

## Công cụ

![Hộp thoại Cài đặt ở trang Công cụ: các tệp định danh của age, và tần suất đọc của danh sách tiến trình, dịch vụ và giám sát hệ thống](shots/settings-tools.svg)

- *Tệp định danh age*: các tệp khóa mà `age` dùng để giải mã.
- *Đọc tiến trình mỗi*, *Dịch vụ đọc mỗi*, *Giám sát hệ thống đọc mỗi*: tần suất các cửa sổ đó làm mới.
- *Trình quản lý dịch vụ*: trình quản lý dịch vụ mà cửa sổ Dịch vụ làm việc cùng.
- *Dòng nhật ký F3 hiện*: lượng nhật ký của một dịch vụ mà `F3` mở ra lúc đầu.
