<!-- source: 224a1c60d88c -->
# Hướng dẫn lập trình

Mỗi hướng dẫn ít lời giải thích và nhiều mã. Lần đầu hãy đọc theo thứ tự: mỗi hướng dẫn dựa trên các hướng dẫn trước
đó. Các tên liên kết tới [tài liệu tham khảo thư viện](../../reference/README.md).

## navkit: lõi ứng dụng

1. [Tổng quan](01-overview.md) -- ba tầng, kho mã, ứng dụng đầu tiên
2. [Vòng lặp sự kiện](02-event-loop.md) -- một vòng lặp asyncio, lô, hiệu ứng, khung hình, tác vụ và luồng
3. [Widget](03-widgets.md) -- hình học, vẽ, tiêu điểm, đầu vào, cây widget và vòng đời của nó
4. [Giá trị phản ứng](04-reactive.md) -- `reactive`, `computed`, `effect` và ràng buộc
5. [Sự kiện, lệnh và phím](05-events-commands-keys.md) -- phát sự kiện, lệnh, bảng phím, thanh phím
6. [Bảng định kiểu](06-stylesheets.md) -- `.nss`, thứ tự xếp chồng, phần và thuộc tính kiểu

## navml: đánh dấu và thư viện widget

7. [Ngôn ngữ `.nml`](07-nml-syntax.md) -- một tài liệu từ đầu đến cuối
8. [Thành phần](08-components.md) -- nửa đánh dấu và nửa Python, `navml build`, mixin
9. [Hộp thoại và điều khiển](09-dialogs-and-controls.md) -- dựng một hộp thoại, chạy nó, đọc câu trả lời của nó
10. [Cửa sổ và menu](10-windows-and-menus.md) -- màn hình nền, cửa sổ, thanh menu, menu ngữ cảnh
11. [Widget từ Python](11-widgets-from-python.md) -- tạo, thay đổi, ràng buộc, gỡ bỏ và đóng trong mã
12. [Cơ sở dữ liệu](12-database.md) -- mô hình, truy vấn và tài liệu mô hình
13. [Bản dịch và văn bản từ phải sang trái](13-i18n.md) -- `tr`, danh mục, vẽ văn bản an toàn với bidi

[Phòng trưng bày widget](widgets/README.md) có một trang cho mỗi widget dùng chung: một hình ảnh, markup, điều
tương tự trong Python, các thuộc tính và phím của nó.

## Navigator: trình quản lý tệp

14. [Bên trong Navigator](14-navigator-app.md) -- ứng dụng, bảng, lệnh, cài đặt, thao tác tệp, ổ đĩa
15. [Viết plugin](15-plugins.md) -- một plugin từ `plugin.toml` đến một lệnh đã đăng ký
16. [Kiểm thử](16-testing.md) -- chạy ứng dụng không màn hình (headless) và khẳng định trên nó
17. [Mở rộng trình soạn thảo và trình xem](17-editor-extensions.md) -- phần mở rộng của trình soạn thảo và các dấu
    của chúng, lệnh trên trình soạn thảo, ngăn bên cạnh văn bản, hiển thị như F3
