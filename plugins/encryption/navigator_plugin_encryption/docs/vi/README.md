# Mật mã

*Tệp > Mã hóa > Mật mã* mã hóa và giải mã tệp bằng GnuPG (`gpg`) hoặc `age`. Một chương trình chưa được cài đặt
sẽ bị làm mờ.

![Hộp thoại Mã hóa tệp: chương trình, cụm mật khẩu hoặc khóa của người nhận, và hai tùy chọn](shots/encryption.svg)

*Mã hóa* làm việc trên các tệp đã đánh dấu, và mọi thứ bên trong một thư mục đã đánh dấu. Mỗi tệp được ghi ngay
bên cạnh chính nó dưới tên `NAME.gpg` hoặc `NAME.age`.

- *Chương trình* là *GnuPG (gpg)* hoặc *age*.
- *Mã hóa theo* một *Cụm mật khẩu*, gõ hai lần, hoặc theo *Khóa người nhận*. Các người nhận cách nhau bằng dấu
  cách: ID khóa hoặc dấu vân tay đối với gpg, khóa hoặc tệp khóa đối với age. *Khóa* chọn từ các khóa của gpg.
- *ASCII armor* ghi các tệp đã mã hóa dưới dạng văn bản; gpg đặt tên chúng là `NAME.asc`.
- *Xóa bản gốc* gỡ bỏ từng tệp khi bản mã hóa của nó đã được ghi.

*Giải mã* làm việc trên các tệp mã hóa đã đánh dấu, hoặc tệp dưới con trỏ, và ghi từng tệp trở lại bên cạnh chính
nó, với tên bỏ phần đuôi. Cụm mật khẩu chỉ được hỏi khi một tệp cần nó, và chỉ một lần cho tất cả.
