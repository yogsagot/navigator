# Git

Plugin git đưa git vào Navigator: trạng thái của từng tệp và nhánh hiện tại trong các bảng, cùng các công cụ git của
PyCharm -- lịch sử của kho với các nhánh của nó, một cửa sổ để stage và commit thay đổi, và hộp thoại nhánh. Plugin làm
việc trên kho chứa thư mục của bảng hoạt động và tự chạy lệnh `git`, nên chỉ cần cài git là đủ.

| Lệnh | Phím | Mở ra |
|---|---|---|
| `Tiện ích > Các plugin > Git > Log` | `Ctrl+Shift+G` | [Log](#log) |
| `Tiện ích > Các plugin > Git > Commit...` | `Alt+Shift+G` | [Cửa sổ Commit](#cửa-sổ-commit) |
| `Tiện ích > Các plugin > Git > Nhánh...` | `Ctrl+Shift+B` | [Nhánh](#nhánh) |

Phím nào đã được plugin khác hoặc phím tắt của chính bạn dùng thì được để trống; `Tùy chọn > Cấu hình > Phím tắt` liệt
kê phím của các cửa sổ dưới *Log Git* và *Commit Git*. Bên ngoài một kho, các lệnh bị làm mờ và menu cho biết lý do.
Menu chuột phải của một tệp trong bảng (dưới *Các plugin*) có *Git: lịch sử tệp này*, mở Log chỉ của riêng tệp đó.

## Log

Các nhánh nằm bên trái: *Mọi nhánh*, nhánh đang checkout (*HEAD*), các nhánh cục bộ, các nhánh từ xa theo từng remote,
và các thẻ. `Enter` trên một mục sẽ hiện lịch sử của nó.

Các commit nằm bên phải, mới nhất ở trên, mỗi commit kèm đồ thị commit, các nhánh và thẻ trỏ vào nó, tiêu đề, tác giả,
ngày và hash ngắn. Những gì bạn gõ đi vào dòng *Lọc* phía trên, dòng này giữ lại các commit có mọi từ đã gõ trong tiêu
đề, tác giả hoặc hash. Log đọc số commit mà `Tùy chọn > Cài đặt > Git` quy định (ban đầu là 1000).

Bên dưới các commit là commit dưới con trỏ (hash, tác giả, ngày và toàn bộ thông điệp) và các tệp nó đã thay đổi.
`Enter` hoặc `F3` trên một tệp sẽ hiện tệp đó cạnh phiên bản của nó trước commit.

| Phím | Tác dụng |
|---|---|
| `Tab`, `Shift+Tab` | Di chuyển giữa các nhánh, các commit và các tệp |
| `Enter` | Trên một nhánh: hiện lịch sử của nó; trên một commit: đến các tệp của nó; trên một tệp: hiện các thay đổi của nó |
| `F3` | Tệp dưới con trỏ cạnh phiên bản của nó trước commit |
| `Ctrl+A` | Lịch sử của mọi nhánh |
| `Ctrl+R` | Đọc lại kho |
| `Esc` | Đóng cửa sổ |

## Cửa sổ Commit

Các thay đổi trong cây làm việc, dưới *Xung đột*, *Đã stage*, *Thay đổi* và *Chưa theo dõi*, mỗi tệp kèm chữ cái mà
các bảng gán cho nó: `M` đã sửa, `A` đã thêm, `D` đã xóa, `R` đã đổi tên, `?` chưa theo dõi, `U` đang xung đột. Một tệp
vừa thay đổi trong phần đã stage vừa thay đổi sau đó được liệt kê hai lần.

| Phím | Tác dụng |
|---|---|
| `Space`, `Ins` | Stage tệp dưới con trỏ, hoặc bỏ stage nếu nó đã được stage; trên tiêu đề của một nhóm: cả nhóm. Stage một tệp đang xung đột sẽ đánh dấu nó là đã giải quyết |
| `Gray +`, `Gray -` | Stage mọi thay đổi, bỏ stage tất cả |
| `Enter`, `F3` | Tệp cạnh phiên bản kia của nó: tệp đã stage cạnh bản của HEAD, các tệp khác cạnh bản đã stage |
| `F4` | Sửa tệp |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Đọc lại cây làm việc |

Viết thông điệp vào dòng *Thông điệp*, hoặc viết toàn bộ trong trình soạn thảo của Navigator bằng *Viết*: lưu nó ở đó,
và cửa sổ sẽ lấy lại thông điệp. Đánh dấu *Sửa commit trước* để thay đổi commit cuối thay vì tạo commit mới; khi đó một
thông điệp trống được điền bằng thông điệp của commit cuối. *Commit* bị làm mờ cho đến khi có thứ gì đó được stage và có
thông điệp. *Hoàn tác* hoàn tác các thay đổi của tệp dưới con trỏ (hoặc của cả một nhóm, trên tiêu đề của nhóm) sau khi
hỏi; các tệp git không theo dõi thì không bị động đến.

Cửa sổ đọc lại cây làm việc mỗi khi Navigator lưu một tệp hoặc hoàn tất việc sao chép, di chuyển hay xóa.

Các plugin khác có thể thêm cách viết thông điệp vào menu *Git* của cửa sổ: *Đề xuất thông điệp (Trợ lý)* của plugin
assistant viết một thông điệp dựa trên những gì đã stage.

## Nhánh

Một hộp thoại các nhánh: tiêu đề của nó là nhánh đang checkout, tiếp theo là *Nhánh mới*, *Checkout thẻ hoặc phiên
bản*, các nhánh cục bộ và các nhánh từ xa. Chọn một nhánh sẽ mở ra những gì có thể làm với nó:

- *Checkout* chuyển sang nhánh đó. Một nhánh từ xa được checkout thành một nhánh cục bộ mới theo dõi nó.
- *Nhánh mới từ* tạo một nhánh bắt đầu tại đó và checkout nó.
- *Merge vào nhánh hiện tại* merge nhánh đó vào nhánh đang checkout. Khi merge dừng lại vì xung đột, một hộp thoại sẽ
  báo: hãy giải quyết chúng, stage các tệp trong cửa sổ Commit rồi commit.
- *Đổi tên* đổi tên một nhánh cục bộ.
- *Xóa* xóa một nhánh cục bộ sau khi hỏi. Nhánh có các commit không nằm trên nhánh nào khác chỉ bị xóa sau câu hỏi thứ
  hai.

Khi git từ chối (chẳng hạn khi cây làm việc có thay đổi mà việc checkout sẽ ghi đè), thông điệp của chính git được hiển
thị. Sau mỗi thay đổi, các bảng và các cửa sổ đang mở của plugin đọc lại kho.

## Trạng thái trong các bảng

Trong một cây làm việc git, mỗi tệp và thư mục mà bảng liệt kê kết thúc bằng một chữ cái, theo màu của các mục *VCS*
trong `Tùy chọn > Màu sắc`:

| Chữ cái | Ý nghĩa |
|---|---|
| `M` | Đã sửa |
| `A` | Đã thêm (đã stage) |
| `D` | Đã xóa |
| `R` | Đã đổi tên hoặc sao chép |
| `?` | Chưa theo dõi |
| `!` | Bị bỏ qua |
| `U` | Chưa merge: một xung đột cần giải quyết |

Một thư mục nhận chữ cái mạnh nhất trong những gì thay đổi bên dưới nó (`U`, rồi `M`, `D`, `R`, `A`, `?`); một tệp bị
bỏ qua không ảnh hưởng gì đến thư mục của nó. Tiêu đề của bảng ghi tên nhánh, kèm số commit nhánh đi trước và đi sau
upstream của nó (`main ↑2↓1`; một HEAD tách rời hiện commit của nó), và chú giải của tiêu đề nói điều tương tự bằng lời.
Tên nhánh nhường chỗ trước khi đường dẫn bị cắt ngắn đến mức không đọc được.

Git được đọc sau mỗi lần liệt kê, trên luồng riêng của plugin, nên một `git status` chậm không bao giờ làm bảng bị chờ.
Khi bật *Tự làm mới panel* (`Tùy chọn > Trình quản lý tệp > Thiết lập`), một `git add` hay `git commit` thực hiện bên
ngoài Navigator được thấy ngay. Chỉ đĩa cục bộ được đọc, không bao giờ là tệp nén hay danh sách *Tìm:*.

## Cài đặt

`Tùy chọn > Cài đặt > Git`:

| Cài đặt | Tác dụng |
|---|---|
| *Số commit đọc mỗi lần* | Số commit mà Log đọc |
| *Vẽ đồ thị commit* | Đồ thị bên cạnh các tiêu đề |
| *Mở Log trên mọi nhánh* | Log bắt đầu với lịch sử của mọi nhánh, nếu không thì với nhánh đang checkout |
| *Trạng thái git* | Chữ cái của từng tệp và tên nhánh trong các bảng ([Trạng thái trong các bảng](#trạng-thái-trong-các-bảng)) |
