# Cron

Plugin cron hiển thị trong một cửa sổ mọi thứ chạy theo lịch trên máy tính này: crontab của riêng bạn, các crontab của
hệ thống (`/etc/crontab` và `/etc/cron.d`), và các bộ hẹn giờ của systemd, cả của hệ thống lẫn của riêng bạn.

## Cửa sổ

`Tiện ích > Các plugin > Tác vụ Cron và hẹn giờ...` mở cửa sổ này. Mỗi hàng là một tác vụ hoặc một bộ hẹn giờ, cái sẽ
chạy sớm nhất đứng đầu:

| Cột | Nội dung |
|---|---|
| *Lần tới* | Lần chạy kế tiếp, tính từ lịch (với bộ hẹn giờ thì theo systemd cho biết); `@reboot` cho tác vụ chạy lúc khởi động |
| *Lịch* | Lịch cron (`*/15 * * * *`, `@daily`), hoặc *hẹn giờ* |
| *Người dùng* | Chạy dưới danh nghĩa ai |
| *Nguồn* | `crontab` cho tác vụ của bạn, tên tệp hệ thống, hoặc unit của bộ hẹn giờ (*(của bạn)* cho bộ hẹn giờ của riêng bạn) |
| *Lệnh* | Thứ được chạy, hoặc dịch vụ mà bộ hẹn giờ khởi động |

Chú giải của một hàng cho biết bộ hẹn giờ chạy lần cuối khi nào, và tác vụ nằm ở dòng nào của tệp nào. Một tác vụ sẽ
không còn chạy nữa theo lịch của nó được hiển thị mờ. `Ctrl+R` đọc lại mọi thứ.

## Phím

| Phím | Chức năng |
|---|---|
| `F4`, `Enter` | *Sửa*: crontab của bạn, hoặc tệp hệ thống chứa tác vụ, trong trình soạn thảo của Navigator |
| `Ins` | *Mới*: crontab của bạn trong trình soạn thảo, kèm một dòng cho biết cách viết một tác vụ |
| `F3` | *Nhật ký*: nhật ký của dịch vụ thuộc bộ hẹn giờ, được theo dõi trong trình xem (cron ghi đầu ra của các tác vụ vào nhật ký hệ thống, hoặc gửi thư) |
| `F5` | *Chạy ngay*: dịch vụ của bộ hẹn giờ được khởi động ngay; lệnh của tác vụ cron được đặt lên dòng lệnh để bạn đọc rồi chạy |

## Sửa crontab của bạn

`F4` trên một tác vụ của bạn (hoặc `Ins`) mở crontab của bạn trong trình soạn thảo. Khi bạn lưu (`F2`), nó được cài
đặt bằng `crontab`, và cửa sổ đọc lại nó. Nếu cron từ chối -- do lỗi trong một lịch -- điều cron nói sẽ được hiển thị
và không có gì thay đổi: hãy sửa dòng đó và lưu lại.

Các crontab của hệ thống mở ra như vốn có; lưu chúng cần quyền root, và trình soạn thảo sẽ đề nghị điều đó (*Với quyền
root*). Bộ hẹn giờ là một unit của systemd: hãy sửa nó trong `Tiện ích > Các plugin > Dịch vụ` (`F4`).
