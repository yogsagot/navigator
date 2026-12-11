# Máy chủ ngôn ngữ

Máy chủ ngôn ngữ (language server) là một chương trình hiểu một ngôn ngữ -- Python, C, Rust, Go, TypeScript và các
ngôn ngữ khác -- và cho biết văn bản có lỗi gì ngay khi nó đang được viết. Khi bật *Soạn thảo > Tùy chọn > Máy chủ
ngôn ngữ*, trình soạn thảo mở văn bản trên máy chủ dành cho loại tệp của nó, gửi tới đó những gì bạn gõ, và gạch chân
những gì máy chủ báo về. Khi bật *Số dòng*, một dấu bên cạnh số dòng cho biết tình trạng của dòng: lỗi, cảnh báo hoặc
ghi chú.

Máy chủ cũng biết các tên trong văn bản: mỗi tên được định nghĩa ở đâu, được dùng ở đâu, và là gì.

| Phím | Tác dụng |
|---|---|
| `Alt+Down` | Đến vấn đề tiếp theo, quay vòng về vấn đề đầu tiên; thông báo của nó hiện thoáng qua |
| `Alt+Up` | Đến vấn đề trước đó |
| `F12` | Đến nơi tên dưới con trỏ được định nghĩa, mở tệp của nó nếu đó là tệp khác -- trong một dự án (plugin *projects*), thì trong một thẻ của cửa sổ dự án; nếu có nhiều nơi, chúng được đưa ra trong một hộp thoại |
| `Shift+F12` | Mọi nơi tên dưới con trỏ được dùng, trong một hộp thoại; chọn một nơi để đến đó |
| `Ctrl+Alt+Left` | Quay lại nơi đã rời đi ở lần `F12` hoặc tham chiếu gần nhất; nhấn lần nữa để về nơi trước đó |
| `Ctrl+Shift+I` | Những gì máy chủ nói về tên dưới con trỏ -- kiểu của nó, tài liệu của nó -- hiện bên cạnh, cho tới phím kế tiếp |
| `Ctrl+Space` | Các tên có thể đặt tại con trỏ, trong một hộp bên dưới nó; gõ tiếp để thu hẹp danh sách, `Enter` đặt tên được chọn vào chỗ tên đang gõ dở. Nếu chỉ có một tên, nó được chèn ngay |
| `Ctrl+Shift+Space` | Lời gọi hàm chứa con trỏ: các tham số của nó, tham số đang gõ được làm nổi bật |
| `Ctrl+Alt+L` | Trình bày lại văn bản theo cách của máy chủ: thụt lề, khoảng trống, ngắt dòng. Khi có khối đã đánh dấu, chỉ các dòng của khối, nếu máy chủ làm được |
| `Shift+F6` | Đổi tên cái tên dưới con trỏ: nó hỏi tên mới, rồi đổi ở mọi nơi tên đó được dùng |
| `Alt+Enter` | Những gì máy chủ đề nghị làm ở đây -- sửa vấn đề dưới con trỏ, dọn dẹp các import -- trong một hộp thoại; chọn một để thực hiện |

Những thay đổi này được thực hiện trong trình soạn thảo, không bao giờ ghi thẳng xuống đĩa: một tệp chưa mở mà thay
đổi chạm tới sẽ được mở trong một cửa sổ riêng, văn bản được thay đổi và để chưa lưu, để bạn có thể xem rồi lưu nó --
hoặc hoàn tác ở đó, mỗi tệp một bước. Một lần hoàn thành tên cần thêm import cũng mang import đó theo, trong cùng một
bước hoàn tác.

Một số việc tự diễn ra khi bạn gõ: sau dấu `.` hộp tên sẽ mở ra, và sau dấu `(` các tham số của lời gọi hiện bên cạnh
con trỏ và đi theo bạn từ tham số này sang tham số kế tiếp khi bạn gõ dấu phẩy -- những ký tự nào làm việc này là do
máy chủ quyết định.

Tất cả đều có trong *Soạn thảo > Máy chủ ngôn ngữ* và, khi nhấp chuột phải trong văn bản, trong *Công cụ máy chủ ngôn
ngữ*, cùng với *Các vấn đề* (`Ctrl+Alt+P`), mục liệt kê mọi vấn đề trong một hộp thoại để chọn một. Để chuột dừng
trên một từ bị gạch chân cũng hiện thông báo của nó. `Ctrl+Shift+I` và `Ctrl+Shift+Space` chỉ tới được Navigator
trong một terminal hỗ trợ giao thức bàn phím kitty; ở nơi khác hãy dùng menu.

Tùy chọn này tắt đối với một trình soạn thảo mới; *Máy chủ ngôn ngữ* trong *Tùy chọn > Cài đặt > Máy chủ ngôn ngữ* bật
nó cho mọi trình soạn thảo. Máy chủ nào chạy cho tệp nào được quy định trong `lsp.ini`, nằm cạnh `navigator.ini`, tệp
mà *Tùy chọn > Sửa tệp máy chủ ngôn ngữ* mở ra:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Mỗi mục (section) là một [mặt nạ tệp](../panels.md#mặt-nạ-tệp); mục đầu tiên khớp với tệp sẽ chọn máy chủ.
- `command` là dòng lệnh của máy chủ. Để trống, hoặc `none`, nghĩa là không có máy chủ cho những tệp đó.
- `language` là tên ngôn ngữ theo cách các máy chủ gọi nó.
- `roots` nêu các tệp hoặc thư mục đánh dấu thư mục gốc của một dự án, được tìm từ thư mục của tệp đi lên. Mỗi dự án
  khởi động máy chủ một lần và mọi tệp trong dự án dùng chung nó, và máy chủ được dừng một phút sau khi tệp cuối cùng
  của nó được đóng.

Tệp này liệt kê các máy chủ thông dụng: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` và `jdtls`. Chúng không phải là một phần của Navigator: hãy cài những
máy chủ bạn muốn. Một máy chủ chưa được cài sẽ được báo một lần, khi một tệp lần đầu cần đến nó. Chỉ các tệp trên đĩa
mới được mở trên máy chủ; một tệp trên ổ đĩa từ xa hoặc trong tệp nén được soạn thảo như trước.
