# Trình xem

`F3` hiển thị tệp dưới con trỏ mà không thay đổi nó. Trình xem mở ngay lập tức, dù tệp lớn đến đâu.

![Trình xem đang mở một tệp Python với văn bản được tô màu, vị trí trong tệp hiện trên khung dưới](shots/viewer.svg)

## Phím

| Phím | Chức năng |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Cuộn |
| `F2` | Ngắt dòng dài, hoặc thôi ngắt dòng |
| `F4` | Chuyển giữa chế độ văn bản, hex và dump |
| `F5` | Đi đến một địa chỉ |
| `F6` | Đổi bộ lọc ký tự |
| `F7` | Tìm; `Shift+F7` tìm tiếp, `Ctrl+F7` tìm ngược lại |
| `Shift+F3` | Hiển thị tệp Markdown, HTML hoặc tương tự ở dạng đã kết xuất, hoặc ở dạng mã nguồn |
| `Shift+F4` | Sửa tệp |
| `Shift+F5` | Lưu tệp dưới một tên khác |
| `Shift+F6` | Chọn bảng mã dùng để đọc văn bản |
| `Ctrl+T` | Theo dõi phần cuối của một tệp đang lớn dần |
| `Ctrl+G` | Chỉ hiển thị các dòng khớp với một đoạn văn bản |
| `Alt+PgDn` | Liệt kê các tệp đã xem trước đó |
| `Esc`, `F3` | Đóng trình xem |

![Cùng tệp đó ở chế độ hex: độ lệch, các byte và các ký tự tương ứng](shots/viewer-hex.svg)

Các lệnh này cũng có trong menu *Xem*, xuất hiện trên thanh menu khi một trình xem đang mở.

Ở chế độ hex, bạn có thể thay đổi byte: gõ các chữ số hex đè lên chúng, hoặc nhấn `Tab` rồi gõ ký tự. `Shift+F2`
ghi các thay đổi vào tệp.

## Mở tệp

| Phím hoặc mục menu | Chức năng |
|---|---|
| `F3`, *Tệp > Xem > Nguyên dạng* | Xem tệp dưới con trỏ theo cách thích hợp nhất với loại của nó, xem bên dưới |
| `Alt+F3`, *Tệp > Xem > Trình xem khác* | Xem tệp trong trình xem của Navigator, không bao giờ dưới dạng bảng, tệp nén hay bằng chương trình của `viewers.ini` |
| *Tệp > Xem > Dạng văn bản*, *Dạng hex* | Mở trình xem ở chế độ văn bản hoặc chế độ hex |
| *Tệp > Xem > Dạng cơ sở dữ liệu* | Mở tệp dBase hoặc SQLite dưới dạng [bảng](#bảng), bất kể tên tệp |
| *Tệp > Xem > Dạng bảng tính* | Mở tệp CSV hoặc TSV dưới dạng bảng |
| *Tệp > Xem > Mở* | Xem một tệp bạn chọn trong [hộp chọn tệp](dialogs.md#chọn-một-tệp), không cần đến trình quản lý tệp |
| `Alt+PgDn` | Xem một tệp trong danh sách các tệp đã xem trước đó |

`F3` mở tệp dBase, SQLite hoặc CSV dưới dạng bảng và đi vào bên trong tệp nén, giống như `Enter`. Ngoài ra, khi
`viewers.ini` chỉ định một chương trình cho tệp, chương trình đó sẽ hiển thị tệp ([liên kết tệp](user-menu.md#liên-kết-tệp));
nếu không thì trình xem của Navigator hiển thị. Khi bỏ chọn *Trình xem tích hợp* trên trang [Hệ thống](settings.md#hệ-thống)
của phần cài đặt, `F3` chạy chương trình của `viewers.ini`, nếu không có thì chạy `$PAGER`.

`F3` trên một thư mục sẽ tính kích thước của mọi thứ bên trong nó.

## Những gì được hiển thị đặc biệt

Một số tệp được hiển thị dưới dạng khác với văn bản của chúng. `Shift+F3`, hoặc *Xem > Xem markup*, chuyển giữa
dạng đó và văn bản gốc của tệp; một dấu trên khung dưới, chẳng hạn `{Markdown}`, bị gạch ngang khi bạn đang xem
văn bản, và nhấp chuột vào nó cũng chuyển đổi.

![Một tệp Markdown hiển thị như một trang: tiêu đề được gạch chân, một đoạn văn, một danh sách có dấu đầu dòng và một bảng, cùng {Markdown} trên khung dưới](shots/markup-view.svg)

- **Markdown và HTML** được hiển thị như một trang: tiêu đề, danh sách, bảng, trích dẫn và khối
  mã được dàn trang, còn các đoạn văn được dàn theo chiều rộng của cửa sổ. Terminal của bạn có thể mở một liên kết
  trên trang. Tìm bằng `F7` sẽ tìm trong văn bản của chính tệp và chỉ ra vị trí đó trên trang.
- Với [plugin](plugins.md) *documents*, **các tệp reStructuredText, EPUB, Word và OpenDocument** cũng được hiển thị như một
  trang, còn **tệp PDF** dưới dạng văn bản, từng trang một: hình ảnh trong đó bị bỏ qua, và `F7` không tìm
  được văn bản của PDF, vốn được nén bên trong tệp.
- **Tranh ANSI** (`.ans`) được vẽ bằng màu của chính nó, như màn hình DOS hay một BBS từng vẽ: các khối và đường kẻ
  của bảng mã 437, mười sáu màu VGA, và các lần di chuyển con trỏ của nó. `Shift+F3` hiện các mã escape của nó thay
  vào đó.
- **Hình ảnh** được vẽ thành hình trên terminal có khả năng vẽ, qua giao thức đồ họa của kitty hoặc sixel. Phần
  lớn các loại hình cần gói Python Pillow (`pip install navigator-fm[images]`); không có gói này thì chỉ vẽ được
  PNG trên kitty. Ở những nơi khác, các byte của hình được hiển thị. `--graphics` trên
  [dòng lệnh](command-line.md#màu-sắc-và-ký-tự) cho biết terminal làm được gì khi việc hỏi terminal bị trục trặc.
- **JSON, YAML, TOML, XML và property list** mở dưới dạng văn bản, và `Shift+F3` hiển thị chúng dưới dạng [cây
  dữ liệu](#cây-dữ-liệu).
- **Tệp dBase, SQLite và CSV** mở dưới dạng [bảng](#bảng) các bản ghi trong một cửa sổ riêng.

Tệp lớn hơn 4 MB, hoặc hình ảnh lớn hơn 64 MB, được hiển thị dưới dạng văn bản. Phần cài đặt
[Kiểu xem](settings.md#kiểu-xem) cho biết loại tệp nào được hiển thị đặc biệt, và theo những mặt nạ tệp nào.

## Xem nhanh

`Ctrl+Q` hiển thị tệp dưới con trỏ ở vị trí của bảng kia, và đi theo con trỏ khi nó di chuyển. `Tab` chuyển bàn
phím vào khung xem, nơi các phím của trình xem hoạt động.

![Xem nhanh ở vị trí của bảng phải: văn bản của tệp LICENSE dưới con trỏ của bảng trái](shots/quick-view.svg)

## Tìm kiếm

`F7` tìm trong tệp. `Shift+F7` tìm tiếp và `Ctrl+F7` tìm ngược lại.

![Hộp Tìm của trình xem: đoạn văn bản, cùng đoạn đó dưới dạng byte hex, các tùy chọn và hướng tìm](shots/viewer-find.svg)

- *Tìm* là đoạn văn bản cần tìm. *Hex* là cùng nội dung tìm kiếm viết dưới dạng byte bằng các chữ số hex; hãy gõ
  vào dòng nào phù hợp với thứ bạn đang tìm.
- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường.
- *Nguyên từ* bỏ qua những chỗ đoạn văn bản là một phần của từ dài hơn.
- *Hướng*: *Tiến* về phía cuối tệp, hoặc *Lùi* về phía đầu tệp.

Khi tìm trong tệp lớn, tiến độ được hiển thị, và *Dừng*, `Esc` hoặc `Enter` kết thúc việc tìm.

## Đi đến một địa chỉ

`F5` ở chế độ hex hỏi một *Địa chỉ*, tức một vị trí trong tệp viết bằng hex, và hiển thị tệp từ vị trí đó.

## Lọc dòng

`Ctrl+G`, hoặc *Xem > Lọc dòng*, chỉ hiển thị các dòng có chứa một đoạn văn bản.

![Hộp Lọc dòng: đoạn văn bản error, cùng các tùy chọn Biểu thức chính quy, Phân biệt hoa thường và Đảo ngược](shots/filter-lines.svg)

- *Biểu thức chính quy* coi đoạn văn bản là một biểu thức chính quy.
- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường.
- *Đảo ngược (dòng không khớp)* hiển thị các dòng không chứa đoạn văn bản đó.

## Cây dữ liệu

`Shift+F3` trên tệp JSON, YAML, TOML, XML hoặc property list hiển thị dữ liệu của nó dưới dạng cây, và nhấn
`Shift+F3` lần nữa sẽ quay về văn bản. Hàng dưới cùng là đường dẫn của nút dưới con trỏ.

![Cây dữ liệu của một tệp JSON: các khóa và giá trị, nhánh panels và servers đang mở, và .panels, đường dẫn của nút dưới con trỏ, ở dưới cùng](shots/data-tree.svg)

| Phím | Chức năng |
|---|---|
| `F7` | Tìm trong các khóa và giá trị; `Shift+F7` tìm tiếp |
| `Ctrl+S` | Tìm một khóa ngay khi bạn gõ |
| `Ctrl+Ins` | Sao chép đường dẫn của nút vào bộ nhớ tạm (clipboard) |
| `Ctrl+Shift+C` | Sao chép giá trị của nút vào bộ nhớ tạm (clipboard) |
| `Shift+F4` | Sửa tệp |
| `Esc` | Đóng cửa sổ |

Menu *Dữ liệu* có cùng các lệnh này, cùng với *Mở hết*.

## Tìm trong bảng

`F7` trong bảng tìm một đoạn văn bản trong các bản ghi. `Shift+F7` lặp lại việc tìm.

- *Chuỗi tìm* là đoạn văn bản cần tìm.
- *Phân biệt hoa thường* phân biệt chữ hoa với chữ thường.
- *Phạm vi*: *Trường ở con trỏ* chỉ tìm trong cột có con trỏ, *Mọi trường* tìm trong mọi cột.
- *Hướng*: *Tiến* từ con trỏ về phía bản ghi cuối, *Lùi* về phía bản ghi đầu, hoặc *Cả phạm vi* từ bản ghi đầu
  tiên trở đi.

## Bảng

Tệp dBase, SQLite hoặc CSV mở dưới dạng bảng các bản ghi.

![Một tệp CSV dưới dạng bảng: hàng tiêu đề gồm năm cột và tám bản ghi, cùng 1/8 trên khung dưới](shots/table-view.svg)

- `F2` hiển thị cấu trúc của bảng: các trường và kiểu của chúng.
- `F3` trên một trường memo hiển thị văn bản của memo trong một hộp thoại, nơi các phím của trình xem hoạt động.
- `F6` trên tệp SQLite hỏi một truy vấn. Chỉ truy vấn đọc dữ liệu mới được chạy; tệp không bao giờ bị thay đổi.
- `Shift+F6` trên tệp CSV hoặc TSV đặt cách tệp được chia thành ô: *Dấu phân cách* (*Dấu phẩy*, *Chấm phẩy*, *Tab*,
  *Pipe*, hoặc *Khác* với ký tự gõ bên cạnh), có hay không *Hàng đầu là tiêu đề*, và *Bảng mã*.
