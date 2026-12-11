# Trình khách API

![Một yêu cầu trong trình khách API: phương thức và URL, môi trường, các trang của yêu cầu, và JSON nhận về](shots/api-request.svg)

Trình khách API gửi các yêu cầu HTTP và hiển thị những gì trả về, như Postman và Bruno. Nó giữ các yêu cầu theo cách
của Bruno: một **bộ sưu tập** là một thư mục chứa tệp `bruno.json`, và mỗi yêu cầu là một tệp văn bản `.bru` trong đó,
nên có thể duyệt bộ sưu tập trong bảng, lưu nó trong git và mở nó bằng cả Bruno.

`Enter` trên một tệp `.bru` mở yêu cầu đó trong cửa sổ của nó. *Tiện ích > Các plugin > Trình khách API* có phần còn lại:

| Mục | Tác dụng |
|---|---|
| *Yêu cầu mới...* | Một yêu cầu trong thư mục của bảng, đặt tên trong một hộp. Thư mục không thuộc bộ sưu tập nào sẽ thành một bộ sưu tập |
| *Nhập cURL...* | Một lệnh `curl` được dán vào, mở thành một yêu cầu mới |
| *Nhập Postman...* | Một bộ sưu tập Postman (v2.1) thành một bộ sưu tập trong một thư mục mới của thư mục của bảng |
| *Nhập OpenAPI...* | Một tài liệu OpenAPI 3 (JSON hoặc YAML) thành một bộ sưu tập: một yêu cầu cho mỗi thao tác, một thư mục cho mỗi thẻ, một môi trường cho mỗi máy chủ |
| *Môi trường...* | Các môi trường của bộ sưu tập chứa bảng |
| *Lịch sử...* | Những gì đã gửi, mới nhất trước |

## Cửa sổ yêu cầu

Dòng trên cùng chứa phương thức, URL và *Gửi*; dòng bên dưới là **môi trường** dùng để điền các `{{variables}}` của
yêu cầu. Bên dưới chúng là các trang của yêu cầu:

- *Tham số*: chuỗi truy vấn. Nó theo URL, và URL theo nó.
- *Tiêu đề*: các tiêu đề riêng của yêu cầu. Tiêu đề của các thư mục chứa nó và của bộ sưu tập (`folder.bru`,
  `collection.bru`) được thêm vào khi gửi, tiêu đề riêng của yêu cầu được ưu tiên.
- *Thân*: loại của nó -- không có, JSON, văn bản, XML, biểu mẫu mã hóa URL hoặc biểu mẫu multipart -- và văn bản của
  nó, trong trình soạn thảo, hoặc các trường của nó. Một trường multipart có giá trị `@file(path)` sẽ gửi tệp đó.
- *Xác thực*: không có, *inherit* (của thư mục hoặc của bộ sưu tập), Basic, Bearer, một khóa API trong tiêu đề hoặc
  trong truy vấn, hoặc client credentials của OAuth2, mà mã thông báo được lấy một lần và giữ cho đến khi hết hạn.
- *Biến*: các biến riêng của yêu cầu.

Trên một trang gồm các dòng, `Ins` thêm một dòng, `Enter` sửa nó, `Del` xóa nó và `Space` chuyển nó giữa được gửi và
được giữ nhưng không gửi, như các nút bên cạnh danh sách.

Bên dưới các trang là những gì trả về: trạng thái, thời gian và kích thước, rồi đến thân -- JSON được thụt lề và tô màu,
Markdown và HTML hiển thị như `F3` hiển thị chúng -- và các tiêu đề. Một biến không nơi nào đặt sẽ được nêu tên bên cạnh
môi trường, và được gửi đúng như đã viết.

| Phím | Tác dụng |
|---|---|
| `Ctrl+Enter` | Gửi yêu cầu. *Yêu cầu > Dừng* dừng nó |
| `F2` | Lưu yêu cầu vào tệp `.bru` của nó. Một yêu cầu chưa từng lưu sẽ hỏi tên |
| `F3` | Thân của phản hồi trong một cửa sổ xem |
| `Shift+F3` | Một thân JSON dưới dạng cây dữ liệu của `F3` |
| `Shift+F2` | Lưu thân của phản hồi vào một tệp |

*Yêu cầu > Chép dạng cURL* đặt yêu cầu lên bảng nhớ tạm dưới dạng lệnh `curl`, các biến đã được điền và xác thực đã được
thêm vào. Khi lưu, những gì cửa sổ không hiển thị vẫn được giữ: một bộ sưu tập tạo trong Bruno giữ nguyên các script và
bài kiểm tra của nó, mà trình khách API không chạy.

## Biến và môi trường

`{{name}}` trong URL, một tiêu đề, một trường hoặc thân được điền khi gửi yêu cầu, từ nguồn đầu tiên đặt nó trong các nguồn
sau: các biến riêng của yêu cầu, của các thư mục chứa nó (gần nhất trước), môi trường đã chọn, rồi đến của chính bộ sưu
tập. `{{process.env.NAME}}` đọc tệp `.env` bên cạnh `bruno.json`, rồi đến môi trường của chính Navigator.

*Môi trường...* liệt kê các môi trường của bộ sưu tập (`environments/NAME.bru`) và các biến của từng môi trường. Một
biến được đánh dấu *Bí mật* giữ giá trị của nó trong keyring của máy tính, không bao giờ trong tệp: tệp chỉ ghi tên nó,
nên có thể chia sẻ bộ sưu tập mà không kèm mật khẩu và mã thông báo. Không có keyring thì hãy đặt giá trị của bí mật
vào tệp `.env` dưới cùng tên.

## Lịch sử

Mỗi yêu cầu đã gửi được giữ lại cùng với những gì nó nhận về. *Lịch sử...* liệt kê chúng; bộ lọc chỉ giữ những dòng
chứa nội dung gõ vào. `Enter` mở một yêu cầu như khi nó được gửi, chưa lưu, kèm câu trả lời; `F3` hiển thị câu trả lời;
`Del` xóa mục đó. *Xóa lịch sử*, trên trang *Khởi động* của *Tùy chọn > Cài đặt*, làm trống nó mỗi lần khởi động, như với các lịch sử riêng của Navigator.

## Trong các bảng

Cột *Phương thức*, khi được đánh dấu trong *Thiết lập cột*, hiển thị phương thức của mỗi yêu cầu bên cạnh tên của nó.
Nhấp chuột phải vào một tệp `.bru` sẽ có *Mở trong trình khách API* và *Chép dạng cURL*, yêu cầu đúng như được viết.

## Cài đặt

*Tùy chọn > Cài đặt > Trình khách API* có thời gian chờ, có theo chuyển hướng và kiểm tra chứng chỉ hay không, kích thước
thân lớn nhất được đọc, số yêu cầu lịch sử giữ lại, và `Enter` trên tệp `.bru` có mở nó ở đây hay không.
Plugin cần `httpx`; không có nó thì không gì được gửi, và cửa sổ yêu cầu cho biết cần cài gì.
