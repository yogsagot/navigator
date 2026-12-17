# Sao lưu

Plugin backups mở các kho [restic](https://restic.net) và [BorgBackup](https://www.borgbackup.org) trong một bảng.
Các snapshot của một kho được liệt kê như các thư mục, và bên trong mỗi snapshot là những gì nó đã lưu. `F3` xem một
tệp như nó từng là vào lúc đó, còn `F5` sao chép tệp và thư mục ra bảng bên kia: bạn có thể khôi phục đúng thứ mình cần
mà không phải khôi phục cả snapshot. Không thứ gì trong kho có thể bị thay đổi từ đây.

Plugin tự chạy `restic` hoặc `borg`, nên chương trình bạn dùng phải được cài đặt. Một lệnh bị thiếu sẽ làm mục menu
của nó chuyển xám, và mục đó cho biết cần cài gì.

## Mở một kho

- `Tiện ích > Liên kết > Kho restic...` hoặc `Kho borg...`, hoặc cũng các mục đó dưới *Liên kết* trong hộp
  `Alt+F1`/`Alt+F2`. Gõ kho giống như bạn đưa nó cho công cụ: một thư mục như `/srv/backup`, hoặc một kho từ xa như
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` hay `ssh://ann@nas/./borg`.
- Trên thư mục của một kho trong bảng, mục *Các plugin > Mở dạng kho sao lưu* của menu chuột phải.

`Alt+H` (*Ngắt kết nối*) đóng nó, như với mọi kết nối.

## Những gì được hiển thị

| Ở đâu | Cái gì |
|---|---|
| Gốc | restic: mỗi snapshot, được đặt tên theo thời điểm tạo và id ngắn của nó (`2026-12-08_101500_ab12cd34`). borg: mỗi bản lưu trữ (archive) dưới tên riêng của nó |
| Bên trong một snapshot | Các tệp và thư mục nó đã lưu, cùng kích thước, thời gian và quyền; liên kết cho biết chúng từng trỏ tới đâu |

restic liệt kê từng thư mục một, nên ngay cả một snapshot khổng lồ cũng mở nhanh. borg chỉ có thể liệt kê trọn cả bản
lưu trữ cùng lúc, nên bước đầu tiên vào một bản lưu trữ borg sẽ đọc toàn bộ tên tệp của nó (một lần: danh sách được giữ
lại). Một bản lưu trữ lớn có thể mất một lúc.

`F3` tải toàn bộ tệp về trước, vì cả hai công cụ đều không đọc được một phần của tệp.

## Mật khẩu

Khi kho được mã hóa, Navigator hỏi mật khẩu của nó (borg gọi là passphrase), và *Lưu vào keyring* giữ nó trong keyring
của máy. Mật khẩu đến công cụ qua môi trường của nó (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), không bao giờ qua một dòng
lệnh mà các chương trình khác có thể thấy.

Nếu môi trường của bạn đã cung cấp mật khẩu cho công cụ (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` và tương tự), sẽ không có gì được hỏi.

Plugin đọc các kho restic mà không khóa chúng (`--no-lock`), nên nó có thể duyệt trong khi một bản sao lưu đang chạy.
Với borg, dòng lệnh 1.x được dùng.
