# Trợ lý

Plugin trợ lý nhờ Claude, mô hình AI của Anthropic, giải thích tệp, viết một lệnh shell cho việc bạn mô tả và viết thông điệp commit. Nó chỉ gửi đi khi bạn chọn một trong các lệnh của nó, và nó cho biết những gì sẽ gửi trước yêu cầu đầu tiên của một phiên.

Bạn cần một khóa API Anthropic, lấy từ Claude Console (`console.anthropic.com`). Đặt khóa trong `Tùy chọn > Cài đặt > Trợ lý` bằng *Khóa API...*, hoặc trong biến môi trường `ANTHROPIC_API_KEY`. Nếu công cụ dòng lệnh của Anthropic đã đăng nhập (`ant auth login`), nó được dùng khi chưa đặt khóa nào. Các yêu cầu được tính phí vào tài khoản của khóa.

## Các lệnh

| Lệnh | Ở đâu | Tác dụng |
|---|---|---|
| *Giải thích tệp này* | `Tiện ích > Các plugin > Trợ lý`, menu chuột phải của một tệp (dưới *Các plugin*) | Gửi tệp dưới con trỏ và mở lời giải thích của Claude trong trình xem: tệp là gì, được tổ chức ra sao, có gì đáng chú ý |
| *Tóm tắt tệp này* | Cũng ở đó | Ý chính của tệp trong vài câu cùng các điểm chính của nó |
| *Lệnh từ mô tả...* | `Tiện ích > Các plugin > Trợ lý` | Hỏi lệnh cần làm gì, rồi đặt lệnh Claude viết lên dòng lệnh, kèm một ghi chú nói lệnh đó làm gì. **Lệnh không được chạy**: hãy đọc nó, sửa nếu cần, và tự nhấn `Enter` |
| *Đề xuất thông điệp (Trợ lý)...* | Cửa sổ Commit của plugin git, menu `Git` | Gửi những gì đã stage (`git diff --cached`) và đặt thông điệp Claude viết vào dòng thông điệp. Hãy sửa nó trước khi commit |

Câu trả lời của *Giải thích* và *Tóm tắt* là các trang Markdown, được giữ trong thư mục bộ nhớ đệm của Navigator, nên bạn có thể mở lại chúng từ `Lịch sử xem tệp`.

## Những gì được gửi

- *Giải thích* và *Tóm tắt*: tên tệp và văn bản của nó. Với tệp lớn hơn giới hạn trong cài đặt (ban đầu là 256 KiB), bạn sẽ được hỏi: bạn có thể gửi phần đầu của nó hoặc không gửi gì. Tệp nhị phân không được gửi.
- *Lệnh từ mô tả*: những gì bạn đã gõ, đường dẫn thư mục của bảng đang hoạt động, tên shell và tên hệ điều hành của bạn. Không có tên tệp nào và không có nội dung tệp nào.
- *Đề xuất thông điệp*: các thay đổi đã stage, tối đa đến cùng giới hạn đó.

Yêu cầu đầu tiên của mỗi phiên Navigator sẽ hỏi trước khi gửi, nêu rõ những gì được gửi và mô hình. Không có gì được gửi khi Navigator khởi động, khi một thư mục được liệt kê hay khi bạn xem một tệp.

Khi mô hình từ chối trả lời, bạn sẽ được báo. Với Opus và Sonnet, yêu cầu mang theo cơ chế dự phòng phía máy chủ của Anthropic: nếu một mô hình từ chối vì lý do an toàn, một mô hình khác do Anthropic chọn sẽ trả lời thay, ngay trong cùng yêu cầu đó.

## Cài đặt

`Tùy chọn > Cài đặt > Trợ lý`:

| Cài đặt | Tác dụng |
|---|---|
| *Mô hình* | Claude Opus 5.5 (mạnh nhất, mặc định ban đầu), Sonnet 5.5 (nhanh hơn, nửa giá) hoặc Haiku 5.5 (nhanh nhất và rẻ nhất) |
| *Mức nỗ lực* | Mô hình suy nghĩ bao nhiêu trước khi trả lời. Ban đầu là *Trung bình*; *Cao* chậm hơn và tốn hơn, *Thấp* nhanh hơn |
| *Phần tệp gửi tối đa* | Giới hạn, tính bằng KiB, mà vượt quá thì bạn được hỏi về tệp |
| *Hỏi trước yêu cầu đầu của phiên* | Khi tắt, không có gì được hỏi trừ khi tệp quá lớn |
| *Khóa API...* | Đặt khóa, được giữ trong keyring của máy khi đánh dấu *Lưu vào keyring*, nếu không thì trong `navigator.ini` dưới dạng văn bản thuần. Một khóa rỗng sẽ xóa nó. Dòng bên cạnh cho biết khóa đang dùng đến từ đâu |
