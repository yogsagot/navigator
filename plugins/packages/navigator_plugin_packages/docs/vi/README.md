# Các gói

Plugin gói cho bạn biết một tệp đến từ gói đã cài nào, và cho phép duyệt những gì mỗi gói đã cài. Nó đọc cơ sở dữ
liệu gói của chính hệ thống: của dpkg trên Debian và Ubuntu, của pacman trên Arch, của rpm trên Fedora và openSUSE.

## Cột Gói

Hộp *Thiết lập cột* (`Alt+K`) có cột *Gói* cho chế độ xem chi tiết, ban đầu tắt: gói đã cài từng tệp. Các tệp không do
gói nào cài, và các thư mục mà nhiều gói dùng chung, không hiển thị gì. `Alt+B` (thứ tự sắp xếp) có *theo gói*.

Lần đầu cột được hiển thị, cơ sở dữ liệu gói được đọc ở chế độ nền, mất vài giây trên một hệ thống có nhiều gói; cột
được điền khi đọc xong. Nó chỉ được đọc lại sau khi có gói được cài hoặc gỡ bỏ.

## Gói của tệp này

*Gói của tệp này* trong menu chuột phải của một tệp (dưới *Plugin*) cho biết gói nào đã cài tệp đó, kèm phiên bản của
gói, và đề nghị liệt kê mọi tệp của gói đó thành một danh sách tìm kiếm, để xem hoặc sao chép chúng; `..` quay lại thư
mục.

Trên một hệ thống mà `/bin` là liên kết tới `/usr/bin`, tệp vẫn được tìm thấy dù gói của nó liệt kê đường dẫn nào
trong hai đường dẫn đó.

## Các gói đã cài

`Tiện ích > Liên kết > Các gói đã cài...`, hoặc địa chỉ `pkg:///`, mở một bảng gồm mọi gói đã cài, kèm kích thước đã
cài của nó. Bên trong một gói là các tệp nó đã cài, trong các thư mục của chúng, đúng như chúng hiện có trên ổ đĩa:
`F3` xem một tệp và `F5` sao chép nó ra ngoài. Không thể thay đổi gì ở đó.

Trong bảng đó, *Đến tệp trên ổ đĩa* trong menu chuột phải (dưới *Plugin*) đưa bảng tới nơi tệp thực sự nằm.
