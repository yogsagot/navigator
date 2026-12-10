# Khởi động Navigator

Lệnh là `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` và `RIGHT` là các thư mục mà hai bảng mở ra. Nếu chỉ có một, cả hai bảng mở tại đó; nếu không có, cả hai
mở tại thư mục hiện hành. Mỗi tham số có thể là địa chỉ của một nơi khác ngoài ổ đĩa, chẳng hạn
`sftp://user@host/dir` hoặc `trash:///`, hoặc một địa chỉ do [plugin](plugins.md) thêm vào, chẳng hạn `ftp://host/`; xem
[Những nơi khác ngoài ổ đĩa](drives.md).

Một tùy chọn đưa ra trên dòng lệnh chỉ có hiệu lực trong phiên đó. Nó được ưu tiên hơn
[cài đặt](settings.md) và không bao giờ được ghi lại vào đó.

## Tệp và vị trí

| Tùy chọn | Chức năng |
|---|---|
| `-e FILE`, `--edit FILE` | Mở tệp trong [trình soạn thảo](editor.md) khi khởi động. Dùng nhiều lần để mở nhiều tệp. Một tên chưa tồn tại sẽ được tạo khi bạn lưu |
| `--config PATH` | Đọc và lưu cài đặt trong một tệp khác thay vì `~/.config/navigator/navigator.ini` |
| `--database PATH` | Giữ lịch sử và dấu trang trong một tệp khác thay vì `~/.local/state/navigator/navigator.db` |
| `--version` | In ra phiên bản và bản Navigator nào đang được cài đặt, rồi thoát |

Các tệp nằm cạnh `navigator.ini` -- [menu người dùng và liên kết tệp](user-menu.md), phím tắt, bảng màu --
không di chuyển theo `--config`: chúng vẫn ở `~/.config/navigator`.

## Màu sắc và ký tự

| Tùy chọn | Chức năng |
|---|---|
| `--theme NAME` | Dùng một bảng màu khác |
| `--list-themes` | In ra tên các bảng màu, rồi thoát |
| `--palette dos` | Hiển thị mỗi màu như card VGA của DOS Navigator đã hiển thị, bất kể bảng màu riêng của terminal |
| `--palette terminal` | Để mười sáu màu cho bảng màu riêng của terminal |
| `--reprogram-palette` | Đặt mười sáu màu của terminal thành màu của DOS khi Navigator chạy, cho terminal không thể nhận màu theo cách nào khác |
| `--colors DEPTH` | Terminal hiển thị bao nhiêu màu: `mono`, `8`, `16`, `256` hoặc `truecolor`. `auto` dựa vào `$COLORTERM` và `$TERM` |
| `--glyphs SET` | Phông chữ của terminal vẽ được những ký tự nào: `ascii` vẽ khung bằng `+` và `-`, `unicode` vẽ khung hộp, `nerd` thêm biểu tượng cạnh mỗi tên tệp cho Nerd Font. `auto` tự đoán |
| `--marks LOOK` | Hộp kiểm và nút chọn trông như thế nào: `dos` là `[X]` và `(•)`, `brackets` là `[✓]` và `(●)`, `boxes` không có ngoặc |
| `--charset NAME` | Bộ ký tự của terminal không dùng UTF-8, chẳng hạn `koi8-r`, `cp866` hoặc `iso8859-2`. Nếu không có, dùng bộ ký tự của locale |
| `--graphics HOW` | Trình xem vẽ hình như thế nào: `kitty`, `sixel`, hoặc `none` để hiển thị các byte của hình. Nếu không có, terminal sẽ được hỏi |
| `--no-dim-modal` | Giữ nguyên màu đầy đủ cho những gì nằm sau hộp thoại, thay vì làm mờ; `--dim-modal` bật lại việc làm mờ |

[Phím và màu sắc](customizing.md#màu-sắc) có thêm thông tin về chủ đề.

## Ngôn ngữ và hướng chữ

| Tùy chọn | Chức năng |
|---|---|
| `--language CODE` | Ngôn ngữ của nhãn và thông báo, chẳng hạn `lv`, `ru`, `ja` hoặc `en`. Nếu không có, dùng *Ngôn ngữ* trong cài đặt, nếu không nữa thì dùng `$LANG` |
| `--direction auto` | Lật ngược màn hình khi ngôn ngữ được viết từ phải sang trái, chẳng hạn tiếng Hebrew hoặc tiếng Ả Rập. Nếu không có tùy chọn, dùng *Hướng chữ* trong cài đặt, vốn ban đầu là giá trị này |
| `--direction rtl` | Lật ngược màn hình bất kể ngôn ngữ, để màn hình đọc từ phải sang trái |
| `--direction ltr` | Không bao giờ lật ngược màn hình |
| `--bidi app` | Navigator tự dàn văn bản từ phải sang trái trước khi gửi đi. Nếu không có tùy chọn, terminal sẽ được nhận diện và cách đúng được chọn |
| `--bidi words` | Mỗi từ viết từ phải sang trái được gửi đi ở dạng đảo ngược, cho terminal như kitty vốn tự đảo lại |

Các lựa chọn tương tự có trên trang [Giao diện](settings.md#giao-diện) của phần cài đặt.

## Khi có sự cố

| Tùy chọn | Chức năng |
|---|---|
| `--on-error dialog` | Một lỗi bất ngờ hiển thị hộp thoại với chi tiết của nó, và bạn có thể tiếp tục |
| `--on-error crash` | Một lỗi bất ngờ làm Navigator thoát và in ra chi tiết của nó |

Trong cả hai trường hợp, lỗi được ghi thêm vào `errors.log`, cạnh cơ sở dữ liệu: trong `~/.local/state/navigator`,
hoặc trong thư mục mà `--database` chỉ định. Trang [Hệ thống](settings.md#hệ-thống) của phần cài đặt có cùng lựa chọn
này.

## Bên trong Navigator

Gõ `nav` trên dòng lệnh của chính Navigator không khởi động bản thứ hai: lệnh cho biết Navigator đang chạy rồi và
`Ctrl+O` sẽ quay về đó.
