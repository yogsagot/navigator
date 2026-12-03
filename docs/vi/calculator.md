# Máy tính

`Ctrl+F6`, hoặc *Tiện ích > Máy tính*, mở máy tính. Bạn gõ một biểu thức trên dòng, và giá trị của nó được tính
ngay khi bạn gõ. `Enter` tính biểu thức: biểu thức được đưa vào lịch sử của dòng và giá trị được để ở trạng thái
chọn, nên một chữ số sẽ bắt đầu phép tính mới còn một toán tử sẽ tính tiếp từ giá trị đó.

![Mặt Gọn của máy tính, với một biểu thức trên dòng và giá trị bên dưới](shots/calculator.svg)

## Bốn mặt

Máy tính có bốn mặt, được chọn từ dải ở phía trên, từ menu *Máy tính*, hoặc bằng cách nhấn `Ctrl+F6` lần nữa để
chuyển sang mặt tiếp theo. Nó nhớ mặt bạn dùng lần cuối.

- *Gọn* là một máy tính bỏ túi: các chữ số và bốn phép tính.
- *Cổ điển* hiện giá trị ở năm dạng cùng lúc: thập phân, thập lục phân, nhị phân, bát phân và ký hiệu khoa học.
- *Khoa học* thêm các hàm, lựa chọn đơn vị góc, bộ nhớ và kết quả trước.
- *Lập trình* làm việc với số nguyên có kích thước được chọn, ở bốn hệ cơ số.

Ở các mặt *Gọn*, *Khoa học* và *Lập trình*, một bàn phím dưới dòng gõ vào dòng đó, như bàn phím thật. Một phím hàm
bao lấy con số đứng trước con trỏ: `9` rồi `√` cho ra `SQRT(9)`.

## Biểu thức

| Bạn viết | Ý nghĩa |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Số |
| `$FF`, `0FFh`, `0x1F` | Số thập lục phân |
| `101b`, `0b101` | Số nhị phân |
| `17o` | Một số bát phân |
| `+`, `-`, `*`, `/` | Bốn phép tính |
| `^` | Lũy thừa: `2^10` |
| `%` | Số dư khi chia hai số nguyên |
| `&`, `\|`, `\`, `~` | AND, OR, XOR và NOT theo bit |
| `<<`, `>>` | Phép dịch bit |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Phép so sánh, cho ra 1 hoặc 0 |
| `&&`, `\|\|` | AND, OR của hai giá trị đúng/sai |
| `(`, `)` | Dấu ngoặc |
| `PI` | Số π |

Chữ hoa và chữ thường là như nhau. Phép nhân và phép chia được tính trước phép cộng và phép trừ, còn lũy thừa được
tính trước tất cả.

Các hàm là `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (bình phương), `SQRT` (căn bậc hai), `LN`, `LG`
(logarit cơ số mười), `EXP`, `SIGN`, và `IF(condition, a, b)`, có giá trị `a` khi điều kiện đúng và `b` trong
trường hợp còn lại.

## Cổ điển

![Mặt Cổ điển: biểu thức 2*(3+4) và giá trị 14 của nó ở dạng thập phân, thập lục phân, nhị phân, bát phân và dạng số mũ, với Chép chọn dạng nào được sao chép](shots/calculator-classic.svg)

Năm dòng hiện giá trị ở từng dạng; một số không nguyên hiện phần nguyên của nó ở dạng thập lục phân, nhị phân và
bát phân.

- *Tính* tính biểu thức, như `Enter`.
- *Chép* chọn dạng, và *Sao chép* đưa giá trị vào bộ nhớ tạm (clipboard) ở dạng đó.
- *Đóng* đóng máy tính.

## Khoa học

![Mặt Khoa học: sqrt(2)*sin(45) tính theo độ ra 1, với Deg, Rad và Grad và bàn phím các hàm](shots/calculator-scientific.svg)

- *Deg*, *Rad* và *Grad* chọn đơn vị mà các hàm lượng giác nhận vào và trả về.
- Thêm các hàm: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, và `!` sau một số để lấy giai thừa của nó. `E` là số e.
- `ANS`, hoặc phím *Ans*, là giá trị được tính gần nhất.
- Các phím bộ nhớ: *MS* lưu giá trị, *MR* gọi lại nó, *M+* và *M−* cộng vào và trừ đi từ nó, còn *MC* xóa nó.
- *2nd* và *hyp* thay đổi những gì các phím hàm gõ ra: các hàm ngược, và các hàm hyperbolic.

## Lập trình

![Mặt Lập trình: 255*3+1 hiện thành 2FE, 766, 1 376 và 10 1111 1110 ở bốn hệ cơ số, kích thước từ, Có dấu, và bàn phím các chữ số hex và phép toán bit](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* và *BIN* chọn hệ cơ số bạn gõ số vào. Giá trị được hiện ở cả bốn.
- *QWORD*, *DWORD*, *WORD* và *BYTE* chọn kích thước của số: 64, 32, 16 hoặc 8 bit. Một kết quả không vừa sẽ bị cắt
  theo kích thước đó.
- *Có dấu* đọc số như số có dấu. Khi bỏ chọn, nó không bao giờ âm.
- Phép chia cho ra một số nguyên.
- Các phép toán cũng có thể được viết bằng chữ: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` và `ROR`.
- *Bàn phím đảo bit*, trong menu *Máy tính*, hiện 64 bit thay cho các phím. Một cú nhấp hoặc `Space` đảo một bit.

## Phím

| Phím | Tác dụng |
|---|---|
| `Enter` | Tính |
| `Ctrl+F6` | Mặt tiếp theo |
| `Ctrl+1` đến `Ctrl+4` | Gọn, Cổ điển, Khoa học, Lập trình, khi terminal gửi các phím này |
| `Down` trên dòng | Lịch sử các biểu thức |
| `Esc` | Đóng máy tính |
