# Trình phát

Plugin trình phát phát nhạc ở chế độ nền trong khi bạn làm việc: chọn các bài hát hoặc cả thư mục trong một bảng rồi
phát chúng, và một cửa sổ nhỏ hiển thị hàng đợi. Plugin dùng [mpv](https://mpv.io), chương trình này phải được cài
đặt (gói `mpv`); không có nó, các lệnh bị làm mờ và cho biết điều đó.

## Phát nhạc

`Tiện ích > Các plugin > Phát hàng đợi`, hoặc menu chuột phải (dưới *Plugin*) của một tệp âm thanh hay một thư mục:

| Lệnh | Chức năng |
|---|---|
| *Phát mục đã chọn* | Phát ngay các tệp đã chọn (hoặc tệp dưới con trỏ), thay cho những gì đang trong hàng đợi |
| *Thêm vào hàng đợi* | Thêm chúng vào sau những gì đang trong hàng đợi; phát chúng nếu không có gì đang phát |
| *Hiện trình phát* | Mở cửa sổ của hàng đợi |
| *Dừng* | Dừng phát và làm trống hàng đợi |

Một thư mục được phát trọn vẹn, cùng mọi thứ bên trong. Danh sách phát (`.m3u`, `.pls`, `.cue`) được phát đúng theo
danh sách của chúng.

## Cửa sổ Trình phát

Cửa sổ hiển thị bài đang phát, đã phát được bao nhiêu, âm lượng và hàng đợi (`▶` đánh dấu bài đang phát). Đóng cửa
sổ thì nhạc vẫn phát tiếp; *Hiện trình phát* mở lại nó. Các phím của nó:

| Phím | Chức năng |
|---|---|
| `Space` | Tạm dừng, hoặc phát lại |
| `Enter` | Phát bài dưới con trỏ |
| `Ctrl+Right` / `Ctrl+Left` | Bài tiếp theo / bài trước |
| `Right` / `Left` | Tua tới / tua lui (5 giây) |
| `Gray +` / `Gray -` | Tăng / giảm âm lượng |
| `Ins` | Thêm vùng chọn của bảng vào hàng đợi |
| `Del` | Gỡ bài dưới con trỏ khỏi hàng đợi |

Các lệnh này cũng có trong menu *Trình phát* của cửa sổ, và có thể gán lại phím trong
`Tùy chọn > Cấu hình > Phím tắt`.

## Khi Navigator thoát

Nhạc dừng lại. Khi tắt `stop_on_exit`, nhạc vẫn phát tiếp, và Navigator lần sau tiếp nhận đúng hàng đợi đó.

## Cài đặt

Trong `navigator.ini`, dưới `[plugin_player]`:

| Cài đặt | Tác dụng |
|---|---|
| `enter_plays` | `Enter` trên một tệp âm thanh sẽ phát nó, thay cho điều `extensions.ini` quy định (ban đầu tắt) |
| `stop_on_exit` | Nhạc dừng khi Navigator thoát (ban đầu bật) |
| `mpv_options` | Các tùy chọn để khởi động mpv (ban đầu `--no-video`: chỉ âm thanh) |
| `seek_seconds` | `Left` và `Right` tua bao xa (5) |
