# Những nơi khác ngoài đĩa

Một bảng có thể hiển thị nhiều hơn các thư mục trên đĩa của bạn. Dù nó ở đâu, các tệp đều được xem, sửa, sao chép
và xóa theo cùng một cách.

## Tệp nén

`Enter` trên một tệp nén, chẳng hạn tệp zip hoặc tar, sẽ đi vào bên trong nó như thể đó là một thư mục. Sao chép
tệp ra khỏi nó, hoặc vào nó, bằng `F5`. [Tệp nén](archives.md) trình bày cách tạo và giải nén.

## Máy chủ, container và thiết bị

*Tiện ích > Liên kết* mở một bảng trên một máy hoặc dịch vụ khác. Mỗi mục giữ một danh sách các kết nối bạn đã tạo,
để kết nối lại; [Kết nối](connections.md) mô tả hộp thoại của nó.

| Mục | Nơi nó đến |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Một máy chủ qua SSH |
| *FTP* | Một máy chủ FTP hoặc FTPS |
| *SMB* | Một thư mục chia sẻ của Windows |
| *S3* | Một bucket trong S3 hoặc một dịch vụ tương thích |
| *Container Docker*, *Container Podman* | Các tệp bên trong một container đang chạy |
| *Thiết bị Android* | Điện thoại hoặc máy tính bảng, qua `adb` |
| *Remote rclone* | Bất kỳ remote nào được thiết lập trong `rclone`, chẳng hạn Google Drive hoặc Dropbox |
| *Liên kết GVfs/KIO* | Bất cứ thứ gì màn hình nền có thể truy cập, chẳng hạn điện thoại qua MTP hoặc máy chủ WebDAV |

Một mục bị tô xám khi chương trình nó cần chưa được cài đặt; chú thích của nó cho biết tên chương trình.

Bạn cũng có thể gõ một địa chỉ ở nơi được hỏi một thư mục, chẳng hạn `sftp://user@host/dir` hoặc
`smb://host/share`.

*Tiện ích > Shell từ xa* mở một shell trên máy chủ, trong container hoặc trên thiết bị. *Tiện ích > Ngắt kết nối*,
`Alt+H`, đóng một kết nối; bảng đang hiển thị nó sẽ quay về đĩa.

## Phân vùng

*Ổ đĩa > Volume* liệt kê các đĩa và phương tiện tháo rời, và gắn, tháo và đẩy chúng ra.

![Cửa sổ Volume: ba phân vùng với loại, mức đầy, dung lượng trống và kích thước của chúng](shots/volumes.svg)

### Ảnh đĩa

`Enter` trên một ảnh đĩa, tệp `.iso` hoặc `.img`, hoặc *Ổ đĩa > Gắn ảnh đĩa* khi con trỏ ở trên một ảnh đĩa, sẽ
gắn nó ở chế độ chỉ đọc và mở nó trong bảng. *Ổ đĩa > Tháo ảnh đĩa*, khi ở trong ảnh đĩa hoặc trên nó, sẽ tháo nó ra
và đưa các bảng đang ở bên trong nó trở về tệp ảnh đĩa. Việc này cần udisks2, thứ mà hầu hết các môi trường màn
hình nền đều chạy; *ENTER gắn ảnh đĩa* trên trang [Panel tệp](settings.md#panel-tệp) của cài đặt tắt phần việc
của `Enter`.

## Thùng rác

![Thùng rác trong một bảng: một thư mục và bốn tệp đã bị xóa, cùng nơi xuất phát của tệp dưới con trỏ và thời điểm nó bị xóa](shots/trash.svg)

`F8` chuyển các tệp trên đĩa vào Thùng rác thay vì xóa chúng khi *F8 chuyển vào Thùng rác* được đánh dấu chọn trên
trang [Panel tệp](settings.md#panel-tệp) của cài đặt. Khi đó hộp thoại [Xóa](file-operations.md#xóa) có
*Chuyển vào Thùng rác* được đánh dấu chọn; bỏ chọn nó để xóa vĩnh viễn các tệp. [Hoàn tác](file-operations.md#hoàn-tác),
`Ctrl+Z`, lấy lại lần chuyển vào Thùng rác gần nhất.

*Ổ đĩa > Thùng rác*, hoặc nhấp đúp vào biểu tượng thùng rác, hiển thị các tệp trong Thùng rác ở bảng hoạt động.
Dòng dưới bảng cho biết tệp dưới con trỏ đến từ đâu và bị xóa khi nào.

- *Tệp > Khôi phục từ Thùng rác* đưa các tệp đã chọn trở về nơi chúng xuất phát.
- `F8` ở đó xóa chúng vĩnh viễn.
- `F5` sao chép chúng ra, như từ bất kỳ thư mục nào.

*Ổ đĩa > Dọn sạch Thùng rác* xóa vĩnh viễn mọi thứ trong Thùng rác, sau khi hỏi.

## Dấu trang

`Alt+F1` và `Alt+F2` mở danh sách các thư mục có dấu trang cho bảng bên trái và bên phải, và `Alt+C` cho bảng hoạt
động. [Dấu trang](bookmarks.md) có các phím của danh sách.
