# Tài liệu

Plugin documents cho phép F3 đọc sách, tài liệu văn phòng, notebook, reStructuredText và PDF. Chúng mở trong chế độ
*Xem markup* của trình xem, được bố cục như một trang HTML: tiêu đề, đoạn văn, danh sách, bảng vẽ bằng ký tự khung, và
các liên kết có thể đi theo. `Shift+F3`, hoặc `Xem > Xem markup`, chuyển về các byte của chính tệp.

| Tệp | Những gì được hiển thị |
|---|---|
| `.epub` | Một cuốn sách EPUB: tựa đề, rồi từng chương theo thứ tự đọc |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Một tài liệu Word: tiêu đề, danh sách đánh số và có dấu đầu dòng, bảng, chữ đậm và nghiêng, liên kết, rồi chú thích cuối trang và chú thích cuối tài liệu |
| `.odt`, `.ott` | Một văn bản OpenDocument: tiêu đề, danh sách, bảng, liên kết, rồi các chú thích |
| `.ods`, `.ots` | Một bảng tính OpenDocument: mỗi trang tính là một tiêu đề và một bảng những gì các ô của nó hiển thị, tối đa 2000 hàng và 256 cột |
| `.odp`, `.otp` | Một bản trình chiếu OpenDocument: mỗi trang chiếu là một tiêu đề và văn bản của nó |
| `.fb2`, `.fb2.zip` | Một cuốn sách FictionBook: tựa đề, tác giả, tóm tắt, rồi các chương, bài thơ và đề từ |
| `.ipynb` | Một notebook Jupyter: các ô Markdown, mỗi ô mã được tô màu theo ngôn ngữ của kernel, và những gì ô đó đã in ra |
| `.rst`, `.rest` | Một trang reStructuredText: các mục, danh sách, bảng, khối nguyên văn và liên kết, đọc bằng docutils |
| `.pdf` | Văn bản của một PDF, từng trang một, đọc bằng pypdf. Hình ảnh bị bỏ qua, và `F7` không tìm thấy văn bản của PDF, vốn được đóng gói bên trong tệp |

Những gì trình xử lý văn bản bố cục — phông chữ, ngắt trang, hình ảnh, cột — không được hiển thị; một hình ảnh được
thay bằng mô tả của nó trong ngoặc vuông, nếu có. Tệp đến 64 MiB sẽ mở được; chỉ văn bản của nó được đọc.

Một tệp không phải là thứ mà tên của nó nói, hoặc bị hỏng, sẽ mở thành một trang nói lý do. Một tài liệu được mã hóa,
hoặc một tài liệu mà các phần của nó khi giải nén sẽ lớn hơn nhiều so với dung lượng tệp, cũng vậy.

## Cài đặt

*Tùy chọn > Cài đặt > Tài liệu* cho biết F3 có hiển thị reStructuredText và PDF hay không, và mỗi loại nhận những tên
tệp nào, dưới dạng các mặt nạ phân cách bằng `;`. Một định dạng bị tắt sẽ mở thành văn bản của chính tệp. Các thay đổi
có hiệu lực từ tệp tiếp theo mà F3 mở.
