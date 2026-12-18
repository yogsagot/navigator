# Nhạc

Plugin nhạc đọc thẻ của các bài hát -- MP3, FLAC, Ogg, Opus, M4A và các định dạng khác --, hiển thị chúng trong các
bảng, đổi tên bài hát theo chúng và sửa chúng.

## Trong các bảng

Hộp *Thiết lập cột* (`Alt+K`) có *Nghệ sĩ*, *Album*, *Tựa đề*, *Bài số* (`3/12`) và *Thời lượng* (`3:45`) cho chế độ xem
chi tiết, ban đầu đều tắt. `Alt+B` (thứ tự sắp xếp) có *theo album và bài số*: theo nghệ sĩ của album, album, đĩa và bài
số, đúng như thứ tự album được phát.

Các bài hát chỉ được đọc khi một trong các cột này đang hiển thị, hoặc bảng được sắp xếp theo album, nên một thư mục
mà bạn không dùng chúng thì không tốn gì.

## Đổi tên theo thẻ

Chọn các bài hát và chọn `Tiện ích > Các plugin > Thẻ nhạc > Đổi tên theo thẻ...` (cũng có trong
`Tệp > Công cụ đổi tên`). Lệnh này mở hộp thoại đổi tên hàng loạt (`Alt+A`) với thẻ của mỗi bài hát làm các trường
của mẫu tên, bắt đầu bằng `[F:track] - [F:title]`: `track01.mp3` trở thành `01 - Hells Bells.mp3`. Hãy đổi mẫu tùy
ý:

| Trường | Điền vào |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Nghệ sĩ, nghệ sĩ của album |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, tựa đề bài hát, thể loại của nó |
| `[F:track]`, `[F:disc]` | Bài số, rộng hai chữ số (`03`); số đĩa |
| `[F:year]` | Năm |

Dấu `/` trong một thẻ (`AC/DC`) trở thành `_`, và một bài hát không có thẻ sẽ để trống trường đó. Mọi thứ hộp thoại
làm được đều có ở đó: xem trước mọi tên mới, các kiểm tra, và `Ctrl+Z`.

## Sửa thẻ

`Tiện ích > Các plugin > Thẻ nhạc > Sửa thẻ...`, hoặc *Nhạc: sửa thẻ...* trong menu chuột phải của một bài hát (dưới
*Plugin*), hiển thị tựa đề, nghệ sĩ, album, nghệ sĩ của album, năm, bài số, đĩa và thể loại. Khi chọn nhiều bài hát,
một trường hiển thị giá trị mà tất cả chúng có chung, và để trống ở chỗ chúng khác nhau: chỉ những trường bạn thay
đổi mới được ghi, vào mọi bài hát đã chọn. Xóa trống một trường mà tất cả đều có sẽ gỡ thẻ đó.

Các bài hát được ghi trên một luồng riêng, kèm hộp tiến trình khi có nhiều bài. `Tệp > Hoàn tác` (`Ctrl+Z`) đặt lại
các thẻ cũ.

Plugin cần gói Python `mutagen`; không có nó, các lệnh bị làm mờ và cho biết điều đó.
