# Plugin

Plugin là mã do người khác ngoài các tác giả của Navigator viết, được Navigator nạp khi khởi động. Một plugin có thể
thêm lệnh, mục menu, cửa sổ, cài đặt, cột của bảng, kết nối và định dạng tệp nén, hoặc từ chối một thao tác (chẳng
hạn, một plugin có thể giữ cho một số tệp không bị xóa). Plugin không có trong DOS Navigator, vốn không có plugin nào.

**Một plugin chạy với quyền của bạn**: nó có thể đọc và thay đổi mọi thứ bạn có thể. Hãy cài plugin từ danh mục, nơi
các plugin đã được người khác đọc qua, hoặc từ những người bạn tin tưởng.

Mọi thay đổi đối với plugin có hiệu lực vào lần khởi động tiếp theo của Navigator. Navigator không bao giờ nạp hay gỡ
một plugin trong khi đang chạy.

## Plugin thêm vào menu ở đâu

Plugin không làm dài thêm các menu của Navigator. Một trò chơi nằm trong `≡ > Trò chơi`, menu con thay cho mục *Trò
chơi* khi đã cài một plugin trò chơi, với trò chơi của chính Navigator đứng đầu. Những gì một plugin thêm vào một menu
khác nằm trong menu con *Các plugin* của menu đó (`Tiện ích > Các plugin`, `Ổ đĩa > Các plugin`), cũng như những gì
nó thêm vào một menu chuột phải nằm trong menu con *Các plugin* của menu ấy. Mỗi menu con chỉ xuất hiện khi có plugin
nào đó đặt gì vào trong.

Một tính năng từng là một phần của Navigator trước khi trở thành một trong
[các plugin của chính Navigator](#các-plugin-của-chính-navigator) vẫn giữ chỗ cũ: *Tệp > Dự án*, *Tệp > Mã hóa > Mật
mã*, *Soạn thảo > Tùy chọn > Xem trước song song*, *Soạn thảo > Máy chủ ngôn ngữ*, *Ổ đĩa > Dung lượng thư mục*, và các mục của *Tiện ích > Liên kết* và *Tiện ích > Shell từ xa*.

## Các plugin của chính Navigator

Các tác giả của Navigator cũng viết những plugin này, nhưng chúng không nằm trong các gói của Navigator: hãy cài một
plugin từ [danh mục](#danh-mục) hoặc bằng `nav plugin install ID`. Sau khi cài, hướng dẫn sử dụng của nó được liệt kê
dưới *Plugin* ở cuối mục lục của Trợ giúp.

| Plugin | Những gì nó thêm vào |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Máy chủ FTP và FTPS, thư mục chia sẻ của Windows và Samba, Amazon S3 và các kho lưu trữ tương thích, và mọi remote mà rclone có |
| `containers`, `k8s` | Container Docker và Podman, thiết bị Android qua adb, pod Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument và các định dạng khác được `F3` hiển thị như một trang |
| `encryption` | *Tệp > Mã hóa > Mật mã*, bằng GnuPG hoặc age |
| `dirsizes` | *Ổ đĩa > Dung lượng thư mục*: thứ gì chiếm chỗ bên dưới một thư mục |
| `preview` | *Soạn thảo > Tùy chọn > Xem trước song song*: Hiện văn bản Markdown hoặc HTML đã kết xuất bên cạnh |
| `lsp` | *Soạn thảo > Máy chủ ngôn ngữ*: Mở văn bản trên máy chủ ngôn ngữ mà lsp.ini chỉ định cho nó |
| `api` | *Tiện ích > Các plugin > Trình khách API*: các yêu cầu HTTP được gửi và giữ theo cách của Bruno, có môi trường và lịch sử; nhập từ Postman, OpenAPI và cURL |
| `irc` | *Tiện ích > Các plugin > Ứng dụng IRC*: IRC theo cách của mIRC, mỗi kênh và cuộc trò chuyện riêng một thẻ, có nhật ký và truyền tệp DCC |
| `projects` | *Tệp > Dự án*: cây của một thư mục bên cạnh trình soạn thảo, các tệp của nó trong các thẻ |
| `processes`, `services` | Danh sách tiến trình và trình theo dõi hệ thống; các dịch vụ của hệ thống |
| `git`, `vcs` | Nhật ký, commit và nhánh của git; chữ cái trạng thái cho git, Mercurial, Subversion và Jujutsu |

Danh mục liệt kê phần còn lại: sao lưu, snapshot, kho mã hóa, thẻ, ảnh, nhạc, công cụ PDF, trình phát nhạc, tác vụ
cron, chia sẻ qua web, trợ lý và trò chơi.

## Hộp thoại Plugin

`Tùy chọn > Plugin` liệt kê mọi plugin, cùng phiên bản và trạng thái của nó:

| Trạng thái | Ý nghĩa |
|---|---|
| Đang chạy | Đã nạp và đang hoạt động |
| Tắt | Bị vô hiệu hóa; Navigator không nạp nó |
| Thất bại | Nó gây ra lỗi khi nạp hoặc khởi động, và đã bị bỏ qua. Các dòng dưới danh sách cho biết lý do trước tiên; [`Vì sao`](#khi-một-plugin-bị-lỗi) hiển thị toàn bộ báo cáo |
| Không hợp Navigator này | Nó được viết cho một phiên bản khác của Navigator, hoặc của giao diện plugin, và không được nạp |
| Bật sau khởi động lại, Tắt sau khởi động lại, Xóa sau khởi động lại, *phiên bản* sau khởi động lại | Một thay đổi đang chờ Navigator khởi động lại |

Các dòng dưới danh sách nói về plugin dưới con trỏ: vì sao nó thất bại hoặc bị bỏ qua, nếu có, rồi đến mô tả, danh
mục và thẻ của nó, rồi nó từ đâu đến: do Navigator cài, cài bằng pip, hoặc là một thư mục trong `plugins/` cạnh
`navigator.ini`.

| Nút | Tác dụng |
|---|---|
| Bật, Tắt | Bật hoặc tắt plugin từ lần khởi động tiếp theo. Điều này được ghi vào `navigator.ini`, dưới `[plugins]` |
| Xóa | Gỡ một plugin do Navigator cài, và hỏi có xóa luôn cài đặt, các bảng của nó trong cơ sở dữ liệu và các tệp của nó không. Plugin cài bằng pip được gỡ bằng pip; plugin trong `plugins/` thì bằng cách xóa thư mục của nó |
| Cài đặt | Cài một plugin từ một tệp hoặc một địa chỉ (xem bên dưới) |
| Danh mục | Mở [danh mục](#danh-mục) |
| Thiết lập | Mở trang của plugin trong `Tùy chọn > Cài đặt`, với plugin đang chạy có trang như vậy |
| Vì sao | Với plugin thất bại hoặc bị bỏ qua: [vì sao](#khi-một-plugin-bị-lỗi), đầy đủ |
| Khởi động lại | Khởi động lại Navigator, giữ nguyên các cửa sổ trên màn hình nền, để các thay đổi có hiệu lực. Nó hỏi về các văn bản chưa lưu và công việc chạy nền giống như khi thoát |
| Đóng | Đóng hộp thoại. Những gì các nút đã làm vẫn được giữ |

## Khi một plugin bị lỗi

`Vì sao` mở một hộp thoại với lý do plugin thất bại và, bên dưới, báo cáo mà Navigator đã ghi vào `errors.log` (cạnh
cơ sở dữ liệu của nó) khi plugin gây ra lỗi lúc được import, đăng ký hoặc khởi động: lỗi và các dòng mã sinh ra nó,
dòng cuối cùng là chính lỗi đó. `Sao chép` đặt lý do và báo cáo vào bộ nhớ tạm, để gửi cho người duy trì plugin. Một
plugin bị bỏ qua trước khi bất kỳ đoạn mã nào của nó chạy (không đọc được `plugin.toml` của nó, hoặc nó dành cho một
Navigator khác) thì không có báo cáo: chỉ có lý do mà thôi.

Các lý do thường gặp:

| Lý do | Cần làm gì |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Plugin cần một thư viện chưa được cài. Cài lại plugin từ danh mục, nơi cài cả những gì nó cần, hoặc tự cài thư viện đó |
| `... is not an installed package` | Một entry point chỉ tới một gói mà Python không tìm thấy: một plugin đã gỡ bằng pip nhưng chưa sạch hẳn. Cài lại hoặc gỡ nó bằng pip |
| `... has the id` | Hai plugin có cùng id; plugin được tìm thấy trước sẽ được nạp và plugin kia bị bỏ qua |

## Danh mục

`Danh mục` đọc chỉ mục plugin, tức danh sách các plugin mà những người duy trì Navigator đã đọc qua, và hiển thị chúng
trong một lưới lớn nhất mà màn hình cho phép. Gõ vào `Tìm` (hoặc cứ gõ ngay trong lưới) để chỉ giữ các plugin có mọi
từ đã gõ trong tên, mô tả hoặc thẻ của chúng. `Danh mục` giữ các plugin thuộc một loại: tệp và ổ đĩa, trình xem và
tài liệu, phát triển, hệ thống, đa phương tiện, năng suất, AI, trò chơi, hoặc tất cả. Mỗi hàng hiển thị:

| Cột | Nội dung |
|---|---|
| Trạng thái | *Đã cài*, *Cập nhật* (đã có bản phát hành mới hơn bản của bạn), *Không khả dụng* (không có bản phát hành nào hợp với Navigator, Python hoặc máy tính này), hoặc để trống: chưa cài |
| Phần bổ trợ, Tên | Id và tên của plugin |
| Danh mục | Loại plugin (trên màn hình đủ rộng; nếu không thì được hiển thị dưới lưới) |
| Mới nhất | Bản phát hành mới nhất của nó hợp với Navigator, Python và máy tính này |
| Đã cài | Phiên bản bạn đang có, nếu có |
| Mô tả | Nó làm gì (trên màn hình đủ rộng; nếu không thì được hiển thị dưới lưới) |

Plugin đã cài được vẽ bằng màu tô sáng của danh sách, bản cập nhật in đậm, còn plugin không khả dụng thì mờ. Nhấp vào
tiêu đề một cột để sắp xếp theo cột đó, nhấp lần nữa để đảo ngược. Dòng phía trên lưới đếm số plugin được liệt kê, bao
nhiêu đã cài và bao nhiêu có bản cập nhật. Dưới lưới là mô tả của plugin tại con trỏ, danh mục và thẻ của nó, và
những gì của nó đã được cài.

Nút bên cạnh cho biết nó sẽ làm gì: `Cài đặt` cài bản phát hành phù hợp mới nhất, `Cập nhật` thay phiên bản của bạn
bằng bản đó, và nút ghi `Đã cài` (và không làm gì) khi bạn đã có bản mới nhất. Nhấp đúp vào một hàng, hoặc `Enter`
trên hàng đó, cũng làm như vậy. Danh mục vẫn mở, hàng chuyển thành *Đã cài*, để bạn có thể chuyển sang plugin tiếp
theo. `Cập nhật tất cả`, ở trên cùng, cập nhật mọi plugin có bản cập nhật, lần lượt từng cái dưới một thanh tiến
trình; `Hủy` dừng lại khi plugin đang được cài đã xong, và plugin nào thất bại sẽ được báo ở cuối trong khi các plugin
còn lại vẫn được cập nhật. Những gì đã cài sẽ chạy từ lần khởi động tiếp theo của Navigator: đóng danh mục sẽ quay
về hộp thoại Plugin, nơi `Khởi động lại` làm điều đó.

Mỗi plugin và mọi thư viện nó cần đều được tải về và kiểm tra theo checksum mà chỉ mục đưa ra; tệp nào khác đi sẽ bị
từ chối. Chỉ mục được ký, và Navigator kiểm tra chữ ký khi `gpg` đã được cài. Khi dòng ở cuối danh mục cho biết chỉ
mục chưa được xác minh, nghĩa là Navigator không kiểm tra được nó, và dựa vào kết nối bảo mật cùng các checksum.

## Cài đặt từ một tệp

`Cài đặt` hỏi wheel của một plugin (tệp `.whl`), một tệp `.zip` chứa gói của nó, hoặc một địa chỉ `https://` của
một trong hai thứ đó. Chưa ai xem xét một plugin được cài theo cách này, nên Navigator sẽ hỏi trước khi cài.

## Từ dòng lệnh

Lệnh `nav plugin` làm những việc tương tự mà không cần mở Navigator:

```
nav plugin list                    mọi plugin và trạng thái của chúng
nav plugin search WORDS            các plugin trong danh mục có những từ đó (--category ID: thuộc một loại)
nav plugin install NAME            một plugin từ danh mục (NAME==VERSION cho một bản phát hành)
nav plugin install FILE.whl        một plugin từ một tệp hoặc địa chỉ https://, sau khi hỏi
nav plugin update                  bản phát hành mới hơn của những gì danh mục đã cài
nav plugin disable NAME            và enable
nav plugin remove NAME             --purge xóa luôn cài đặt, các bảng và tệp của nó
nav plugin info NAME               plugin tự nói gì về mình, và nó nằm ở đâu
```

`nav --no-plugins` khởi động Navigator mà không có plugin nào, điều này hữu ích khi một plugin khiến Navigator không
hoạt động được.

## Nơi lưu plugin

Navigator giữ các plugin nó cài trong `~/.local/share/navigator/plugins/` (dưới `$XDG_DATA_HOME` khi biến này được
đặt), và các tệp riêng của một plugin trong `~/.local/share/navigator/plugin-data/`. Navigator không nạp plugin nào từ
một thư mục mà người dùng khác có thể thay đổi. Các trang trợ giúp của một plugin được liệt kê trong trang mục lục của
trợ giúp này, dưới *Plugin*.
