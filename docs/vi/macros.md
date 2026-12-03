# Macro

Navigator có hai loại macro: các phím bạn ghi lại rồi phát lại ở bất kỳ đâu, và các macro viết trong một tệp dành
cho trình soạn thảo.

## Macro phím

Macro phím là bản ghi những gì bạn gõ. Có chín macro, đánh số từ 1 đến 9, và chúng được giữ lại từ phiên làm việc
này sang phiên sau.

| Phím | Tác dụng |
|---|---|
| `Ctrl+J` `R` `1` đến `9` | Bắt đầu ghi vào macro đó |
| `Ctrl+J` `R` và một chữ số bất kỳ, khi đang ghi | Dừng ghi |
| `Ctrl+J` `1` đến `9` | Phát macro đó |

Nhấn lần lượt từng phím: `Ctrl+J`, rồi `R`, rồi chữ số. Trong khi một macro đang được ghi, `>MACRO<` hiện bên cạnh
đồng hồ.

Mọi thứ bạn gõ đều được ghi lại, cả những gì bạn dán, trong bất kỳ cửa sổ hay hộp thoại nào. Không thể bắt đầu hay
dừng ghi khi một hộp thoại đang mở, vì vậy hãy mở hộp thoại sau khi bắt đầu và đóng nó trước khi dừng.

Khi một chương trình đang chạy trong bảng điều khiển (console) hoặc trong một cửa sổ lệnh, `Ctrl+J` được chuyển tới
chương trình đó.

## Macro trình soạn thảo

Macro trình soạn thảo là một danh sách lệnh của trình soạn thảo có kèm tên. `Ctrl+J` `0` trong
[trình soạn thảo](editor.md) liệt kê các macro cho tệp đang được soạn thảo và phát macro bạn chọn.

Các macro nằm trong `macros.ini`, tệp mà *Tùy chọn > Cấu hình > Sửa tệp macro* mở ra. Mỗi mục (section) nêu các tệp
mà macro của nó dành cho, bằng các mặt nạ phân cách bởi `;`. Mục `[*]` dành cho mọi tệp.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Mỗi dòng của một macro là một trong các dạng sau:

| Dòng | Tác dụng |
|---|---|
| `PRINT 'text', n` | Gõ văn bản đó `n` lần; có thể bỏ `n` |
| `GOTOXY x, y` | Đưa con trỏ tới cột `x` của dòng `y`, cả hai đếm từ 0 |
| `GOTOX x`, `GOTOY y` | Chỉ chuyển tới cột, hoặc chỉ chuyển tới dòng |
| `MARK n`, `GOTO n` | Đặt điểm đánh dấu `n`, từ 1 đến 9, hoặc chuyển tới nó |
| `Command, n` | Chạy một lệnh của trình soạn thảo `n` lần |

Trong `PRINT`, văn bản được viết trong dấu nháy đơn, và `''` bên trong đó là một dấu nháy. Bên ngoài dấu nháy, `^M`
là một ký tự điều khiển, ở đây là `Enter`, còn `#13` là một ký tự cho bằng mã của nó.

Một lệnh được viết bằng tên DOS Navigator đặt cho nó, chẳng hạn `WordLeft`, `MoveUp` hay `DelChar`, hoặc bằng tên
của nó trong `keybindings.ini`, chẳng hạn `word_left`. Một tên không được nhận biết sẽ bị bỏ qua, và bạn được báo
đó là tên nào.

Dòng bắt đầu bằng `;` là chú thích.
