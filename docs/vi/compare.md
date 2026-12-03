# So sánh

## So sánh thư mục

*Panel > So sánh thư mục* so sánh các tệp của hai bảng theo tên.

![Hộp thoại So sánh thư mục: so sánh những gì, và làm gì với các tệp khác nhau](shots/compare-directories.svg)

- *So sánh kích thước*, *So sánh thời gian*, *So sánh thuộc tính* và *So sánh nội dung* chọn điều gì khiến hai tệp
  cùng tên được coi là giống nhau. Chỉ *So sánh nội dung* đọc các tệp, và mất nhiều thời gian hơn.
- *Chọn* đánh dấu, trong mỗi bảng, các tệp không có tệp tương ứng ở bảng kia. Sao chép các tệp đã đánh dấu sang
  bên kia sẽ cập nhật thư mục bên kia.
- *Bỏ chọn* thay vào đó bỏ đánh dấu các tệp ấy.
- *Cửa sổ, đệ quy* so sánh các thư mục cùng mọi thứ bên trong, và mở cửa sổ Đồng bộ.

## Đồng bộ

Cửa sổ Đồng bộ liệt kê mọi tệp chỉ có ở một bên hoặc khác nhau, thư mục của bảng trái ở bên trái. Mỗi hàng có một
hành động: sao chép sang phải, sao chép sang trái, xóa, hoặc bỏ qua. Cửa sổ đề xuất một hành động, và menu *Đồng
bộ* thay đổi nó cho hàng dưới con trỏ hoặc cho tất cả các hàng cùng lúc.

![Cửa sổ Đồng bộ: ba tệp khác nhau, mỗi tệp với hướng mà nó sẽ được sao chép, cùng kích thước và ngày ở cả hai bên](shots/synchronize.svg)

- *Đồng bộ*, `F5`, thực hiện các hành động, sau khi hỏi.
- *So sánh tệp*, `Enter` hoặc `F3`, hiển thị hai tệp của hàng cạnh nhau.
- *So sánh lại*, `Ctrl+R`, đọc lại cả hai thư mục.
- *Chỉ hiện bên trái*, *Chỉ hiện bên phải*, *Hiện khác nhau* và *Hiện giống nhau* chọn những hàng nào được liệt kê.
- *Dạng cây*, `Ctrl+T`, liệt kê các hàng dưới dạng cây thư mục.
- *Tùy chọn* cài đặt cách so sánh tệp, và một [mặt nạ tệp](panels.md#mặt-nạ-tệp) cho những tệp được xem xét.

### Tùy chọn

*Tùy chọn* trong cửa sổ Đồng bộ cài đặt những gì được so sánh và so sánh thế nào. *OK* so sánh lại cả hai thư mục.

- *Mẫu tệp* chọn các tệp được xem xét; để trống thì so sánh tất cả. Các mẫu cách nhau bằng `;`. Dấu `-` trước một
  mẫu loại các tệp của nó ra, và dấu `/` sau một mẫu chỉ các thư mục: `*.py;-.git/`.
- *Thời gian coi là bằng nhau* cho biết hai thời điểm phải gần nhau đến mức nào: *Chính xác đến giây*, *Trong vòng
  2 giây (FAT)*, hoặc *Trong vòng một phút (FTP)*.
- *Hoặc lệch đúng một giờ* cũng coi hai thời điểm cách nhau một giờ là bằng nhau, điều mà việc chuyển giờ mùa hè
  gây ra trên đĩa FAT.
- *Bất đối xứng: phải thành bản sao của trái* đề xuất xóa những gì chỉ bên phải có, và sao chép sang phải mọi tệp
  khác nhau, bất kể tệp nào mới hơn.

## So sánh tệp

*Tệp > So sánh tệp* hiển thị hai tệp cạnh nhau với các chỗ khác biệt được đánh dấu. Lệnh này lấy hai tệp đã đánh
dấu của bảng hoạt động. Khi không có tệp nào được đánh dấu, nó lấy tệp dưới con trỏ và tệp cùng tên trong bảng
kia, hoặc, khi không có tệp cùng tên, tệp dưới con trỏ của bảng kia.

![Hai phiên bản của một tệp đặt cạnh nhau, các dòng đã thay đổi và được thêm vào được đánh dấu](shots/compare-files.svg)
