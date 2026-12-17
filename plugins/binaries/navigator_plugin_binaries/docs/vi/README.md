# Tệp nhị phân

Plugin binaries cho biết một tệp thực thi hay một thư viện là gì. `F3` trên tệp đó mở nó dưới dạng cây, giống như cách `F3` hiển thị dữ liệu của một tệp JSON: mở một nhánh bằng `Enter` hoặc `Right`, tìm bằng `F7`, sao chép một giá trị bằng `Ctrl+Shift+C`. `Shift+F3` chuyển sang các byte của tệp, còn `Alt+F3` hiển thị các byte ngay từ đầu.

Tệp được nhận diện qua các byte đầu tiên chứ không qua tên, nên một chương trình không có phần mở rộng cũng mở được:

| Loại | Đến từ đâu |
|---|---|
| ELF | Linux, các hệ BSD và hầu hết các hệ Unix khác: chương trình, thư viện `.so`, đối tượng `.o`, mô-đun nhân |
| PE | Windows và EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS và iOS, kể cả các tệp universal chứa nhiều kiến trúc |

## Cây chứa những gì

- **Tệp**: đường dẫn, kích thước và loại.
- **Phần đầu**: 32 hay 64 bit, thứ tự byte, bộ xử lý, kiểu (chương trình, thư viện, đối tượng), điểm vào. Với ELF, có thêm trình thông dịch chương trình (trình liên kết động).
- **Đầu chương trình**, **Section** (ELF, PE), **Lệnh nạp** và **Segment** (Mach-O): mỗi phần nằm ở đâu trong tệp và trong bộ nhớ.
- **Động** (ELF): các thư viện tệp cần, soname của chính nó và các đường dẫn chạy (run path).
- **Thư viện cần thiết**: mỗi thư viện mà tệp nạp, và nơi nó sẽ được tìm thấy trên máy tính này, hoặc *không tìm thấy*. Với ELF, đây là điều trình liên kết động sẽ làm: các đường dẫn chạy, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` và các thư mục mặc định, chỉ lấy thư viện cùng bộ xử lý và cùng số bit. **Mọi thư viện đã nạp** theo cả nhu cầu riêng của các thư viện, như `ldd` làm, mà không chạy gì cả. Với tệp Windows, chỉ tìm trong thư mục của chính tệp đó.
- **Ký hiệu**, **Ký hiệu động** (ELF, Mach-O), **Nhập** và **Xuất** (PE): mỗi tên, loại và địa chỉ của nó, hoặc *không xác định* khi một thư viện khác cung cấp nó.
- **Chuỗi**: các đoạn văn bản đọc được trong tệp, như `strings` tìm thấy, mỗi đoạn dưới offset của nó.
- **Các vấn đề**: những gì không đọc được, khi tệp bị hỏng hoặc bị cắt cụt. Những gì đọc được vẫn được hiển thị.

Một tệp lớn được đọc dưới hộp *Đang đọc tệp*, có thể hủy bằng `Esc`. Chỉ các tệp trên đĩa mới được đọc theo cách này; trên ổ khác, `F3` hiển thị các byte.

Menu chuột phải của bảng (dưới *Các plugin*) có *Thông tin nhị phân* trên một tệp thực thi hoặc một thư viện, mục này mở cây ngay cả khi `F3` được đặt để hiển thị các byte.

## Cài đặt

`Tùy chọn > Cài đặt > Tệp nhị phân`:

| Cài đặt | Tác dụng |
|---|---|
| *F3 mở thông tin tệp thực thi* | Khi tắt, `F3` hiển thị các byte của tệp nhị phân như với mọi tệp khác; menu chuột phải (dưới *Các plugin*) vẫn mở cây |
| *Chuỗi ngắn nhất* | Số ký tự liên tiếp ít nhất được tính là một chuỗi (ban đầu là 6) |
| *Số chuỗi liệt kê tối đa* | Số chuỗi nhiều nhất mà cây chứa (ban đầu là 50000); 0 không liệt kê chuỗi nào và đọc nhanh hơn |
