# Tệp nén

Navigator hiển thị một tệp nén như một thư mục: `Enter` trên một tệp zip hoặc tar sẽ đi vào bên trong, và các tệp
trong đó có thể được xem và sao chép ra như mọi tệp khác. Trang này nói về việc mở, tạo và giải nén tệp nén.

## Mở tệp nén

![Một tệp zip được mở trong bảng ở chế độ xem chi tiết: các thư mục và tệp với kích thước, kích thước nén, tỷ lệ và ngày, cùng kích thước nén và tỷ lệ của tệp dưới con trỏ](shots/open-archive.svg)

`Enter` hoặc `Ctrl+PgDn` trên một tệp nén sẽ đi vào bên trong; `..` ở cấp trên cùng của nó đưa bạn ra lại. `Enter`
nhận ra tệp nén qua tên: `.zip`, `.tar.gz`, `.7z`, `.deb` và tương tự. *Tệp > Tệp nén > Mở tệp nén*, hoặc
`Ctrl+PgDn`, mở tệp dưới con trỏ như một tệp nén bất kể tên của nó, đó là cách để xem bên trong một thư viện tĩnh
(`.a`), hoặc một AppImage, thứ mà `Enter` sẽ chạy. Khi bỏ chọn *ENTER mở tệp nén* trên trang [Panel
tệp](settings.md#panel-tệp) trong phần cài đặt, chỉ `Ctrl+PgDn` làm được việc này.

Bên trong, `F5` sao chép tệp ra ngoài. Với định dạng có thể thay đổi, `F8` xóa tệp và cũng có thể sao chép tệp vào.
Chế độ xem chi tiết hiển thị kích thước nén của từng tệp và mức độ nó được nén.

| Định dạng | Cần gì | Có thể thay đổi |
|---|---|---|
| ZIP, TAR, và TAR nén bằng gzip, bzip2 hoặc xz | Không cần gì | Có |
| Một tệp đơn nén bằng gzip, bzip2, xz hoặc lzma | Không cần gì | Chỉ tệp đó |
| TAR hoặc một tệp đơn nén bằng zstd | Chương trình `zstd`, với Python trước 3.14 | Có; với tệp đơn thì chỉ tệp đó |
| 7Z | 7-Zip (`7z`, `7zz` hoặc `7za`) | Có |
| RAR | `unrar`, hoặc `7z` hay `7zz` của 7-Zip | Chỉ với `rar` của RARLAB |
| Gói Debian và RPM, CPIO, thư viện tĩnh (`.a`) | Không cần gì | Không |
| Ảnh SquashFS và AppImage | `unsquashfs`, từ squashfs-tools | Không |

Khi thiếu một chương trình, `Enter` cho biết cần cài chương trình nào thay vì chạy tệp. Một tệp nén có mật khẩu sẽ
hỏi mật khẩu.

## Kiểm tra tệp nén

*Tệp > Tệp nén > Kiểm tra tệp nén*, khi ở bên trong một tệp nén, đọc hết các tệp đã chọn và kiểm tra từng tệp,
hoặc kiểm tra cả tệp nén khi con trỏ ở trên `..` và không có tệp nào được đánh dấu. Tệp nào không qua được kiểm
tra sẽ được nêu tên. *Chỉ kiểm tra* trong hộp thoại [Giải nén tệp](#giải-nén-tệp) làm điều tương tự từ bên ngoài.

## Tạo tệp nén

`Shift+F1`, hoặc *Tệp > Tệp nén > Tạo tệp nén*, nén vùng chọn vào một tệp nén mới.

![Hộp thoại Tạo tệp nén: tên tệp nén, loại, mức nén và ba tùy chọn](shots/create-archive.svg)

- *Nén vào* là tên của tệp nén. Dòng này mở sẵn thư mục của bảng kia; một tên không có thư mục sẽ tạo tệp nén
  trong thư mục hiện tại. *Cây* chọn thư mục từ cây thư mục. Nếu tệp nén đã có ở đó, bạn được hỏi có thêm vào nó
  hay thay thế nó.
- *Loại tệp nén* chọn định dạng. Phần đuôi của tên đi theo loại, và gõ một phần đuôi sẽ chọn loại. Một loại cần
  chương trình bạn chưa cài sẽ bị làm mờ, và dòng phía trên các nút cho biết đó là chương trình nào.
- *Mức nén* đánh đổi thời gian lấy kích thước, từ *Không* đến *Ultra*. Các mức mà một định dạng không có sẽ bị làm
  mờ; TAR thuần không có mức nào.
- *Mật khẩu* mã hóa tệp nén. Tùy chọn này có cho ZIP và 7Z khi đã cài 7-Zip, và cho RAR. Bạn được yêu cầu gõ mật
  khẩu lần thứ hai.

Tùy chọn:

- *Lưu đường dẫn* giữ các thư mục của từng tệp bên trong tệp nén, không chỉ tên của nó.
- *Di chuyển tệp* xóa các tệp sau khi chúng đã vào tệp nén.
- *Theo symlink* nén thứ mà liên kết trỏ tới, không phải bản thân liên kết.

## Giải nén tệp

![Hộp thoại Giải nén tệp: nơi giải nén vào, Giải nén kèm đường dẫn được chọn, Chỉ kiểm tra, và các nút OK, Hủy, Cây và Trợ giúp](shots/extract.svg)

`Shift+F2` trên một tệp nén, hoặc *Tệp > Tệp nén > Giải nén*, giải nén nó vào thư mục bạn chỉ định. Khi ở bên
trong một tệp nén, *Giải nén vào* giải nén vùng chọn.

- *Giải nén kèm đường dẫn* tạo các thư mục của tệp nén. Không có nó, mọi tệp đều đi thẳng vào thư mục đích.
- *Chỉ kiểm tra* kiểm tra tệp nén xem có lỗi không và không ghi gì cả.

*Cây* chọn thư mục đích từ cây thư mục.
