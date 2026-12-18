# Quản lý phiên bản

Plugin quản lý phiên bản đánh dấu các tệp trong các bảng cho bản làm việc Mercurial, Subversion và Jujutsu, giống như plugin git đánh dấu chúng cho git. Trong một thư mục của bản làm việc, mỗi mục đã thay đổi có một chữ cái sau tên, theo màu *VCS* trong `Tùy chọn > Màu sắc`:

| Chữ cái | Ý nghĩa |
|---|---|
| `M` | Đã sửa |
| `A` | Đã thêm |
| `D` | Đã xóa, hoặc không còn trên đĩa |
| `R` | Đã đổi tên, hoặc đã bị thay thế |
| `U` | Đang xung đột |
| `?` | Chưa theo dõi (Mercurial và Subversion; Jujutsu theo dõi mọi tệp) |
| `!` | Bị bỏ qua, khi điều đó được bật trong cài đặt |

Một thư mục nhận chữ cái mạnh nhất trong những gì thay đổi bên dưới nó, nên bạn có thể lần theo một thay đổi từ trên xuống.

Các chữ cái được đọc bằng cách chạy `hg status`, `svn status` hoặc `jj diff --summary` ở chế độ nền khi bảng đọc thư mục của nó: bảng không chờ chúng, và chúng xuất hiện ngay sau đó. Chúng được đọc lại mỗi khi bảng được đọc lại (`Ctrl+R`, sau khi sao chép, khi một tệp được lưu). Không có gì được ghi vào bản làm việc, và không có gì được hỏi từ máy chủ: trạng thái của Subversion chỉ là của riêng bản làm việc. Jujutsu ghi nhận các thay đổi của bản làm việc trước, như mọi lệnh `jj` đều làm.

Lệnh cho từng loại phải được cài đặt (`hg`, `svn`, `jj`); nếu không có, các bản làm việc của loại đó đơn giản là không hiện chữ cái nào.

## Jujutsu và git cùng nhau

Một kho Jujutsu tạo bằng `jj git init --colocate` cũng là một kho git, và các chữ cái của plugin git hiện ở đó. Plugin để kho như vậy cho git, trừ khi *colocated_jj* được đặt, khi đó chữ cái của Jujutsu cũng được hiện, ở bên trái chữ cái của git.

## Cài đặt

Trong `navigator.ini`, dưới `[plugin_vcs]`:

| Cài đặt | Tác dụng |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Bật hoặc tắt từng loại (ban đầu bật tất cả) |
| `colocated_jj` | Chữ cái của Jujutsu trong một kho cũng là kho git (ban đầu tắt) |
| `show_ignored` | Đánh dấu các tệp bị bỏ qua bằng `!` (ban đầu tắt: chậm hơn trong các bản làm việc lớn) |
