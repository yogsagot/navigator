<!-- source: 315cf2589486 -->
# Bảng định kiểu

Màu sắc không bao giờ được viết trong mã. Một widget vẽ bằng `self.style` hoặc `self.part_style(...)`, và một bảng định kiểu (stylesheet) `.nss` cho biết chúng là gì. Ngôn ngữ này có hình dạng của CSS: bộ chọn (selector), dấu ngoặc nhọn, thứ tự xếp chồng (cascade) theo độ ưu tiên (specificity).

## Một bảng định kiểu

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

Các khai báo là các trường của [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- hoặc một thuộc tính mà widget khai báo (xem bên dưới). Giá trị là các literal:

| Loại | Cách viết |
|---|---|
| màu có tên | `black` ... `light_gray`, `dark_gray` ... `white` (mười sáu tên màu VGA) |
| chỉ số bảng màu | `0` đến `255` |
| màu thực (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| màu riêng của terminal | `default` (trên `fg` và `bg`) |
| cờ | `true`, `false` |
| biến | `$name` |

Một thuộc tính không xác định, một giá trị không đọc được hoặc một biến chưa được định nghĩa là lỗi, kèm theo dòng gây lỗi.

## Bộ chọn

| Bộ chọn | Khớp với |
|---|---|
| `Panel` | widget có lớp, hoặc một lớp cơ sở, tên là `Panel` |
| `.default` | widget có class đó trong `classes` |
| `:focused` | widget có thuộc tính cùng tên đang đúng (`focused`, `focus_within`, `hovered`, `inert`, hoặc bất kỳ thuộc tính phản ứng nào của bạn) |
| `:not(.hidden)` | phủ định của một bộ chọn ghép |
| `#clock` | widget có `name` là `clock` |
| `Panel::row` | một *phần* (part) do widget vẽ, không phải một widget |
| `Dialog Button`, `Dialog > Button` | con cháu, con trực tiếp |

Độ ưu tiên giống CSS: tên, rồi class và trạng thái, rồi kiểu. Khi ngang nhau, quy tắc được nạp sau thắng. Không có `!important`.

`#name` khớp với [`Widget.name`](../../reference/navkit/widget.md#widgetname) phản ứng, không phải `id` trong markup. Một widget được quy tắc gọi tên cần có `name: "clock"` trong markup của nó.

## Thứ tự xếp chồng

[`style`](../../reference/navkit/widget.md#widgetstyle) của một widget là giá trị tính toán, theo thứ tự này:

1. style của widget cha (mọi trường `Style` đều được kế thừa),
2. các quy tắc khớp,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) của chính widget.

Một widget mà bảng định kiểu không nói gì tới thì trông giống vùng chứa của nó. Không thể gán `style`; hãy định kiểu lại một widget riêng lẻ qua style nội tuyến của nó, hoặc bằng cách gắn cho nó một class:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Chỉ các thuộc tính phản ứng mới làm định kiểu lại: một `:state` đọc một thuộc tính thường chỉ khớp một lần và không bao giờ nữa.

## Phần (part)

Những gì một widget vẽ mà không phải là widget riêng -- các hàng của một danh sách, tiêu đề của một khung -- là một phần. Widget khai báo các phần của nó và truyền trạng thái của chúng khi vẽ.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` nhận các class và trạng thái của phần; chỉ những trạng thái có giá trị đúng mới được tính.
- Một phần kế thừa từ style riêng của widget; trạng thái hoặc class riêng của widget có thể thu hẹp một phần: `Panel:active::row`, `EditWindow.modified::title`.
- Một tên phần mà widget không liệt kê trong `parts` sẽ ném ngoại lệ ở lần vẽ đầu tiên.
- Hãy phân giải một phần một lần cho mỗi hàng hoặc khung hình, không phải cho mỗi ô.

## Thuộc tính style

Một thiết lập không phải màu -- một đường viền, một bộ ký tự -- là một [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) được khai báo trên widget đọc nó. Giá trị mặc định cho biết kiểu; `values` giới hạn một từ khóa trong một tập từ vựng. Các thuộc tính này không được kế thừa.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

Đọc một thuộc tính style cho ra câu trả lời của thứ tự xếp chồng; gán cho nó thì ném ngoại lệ. Một bảng định kiểu nêu tên một thuộc tính mà không widget nào đã import khai báo sẽ bị từ chối, nên **bảng định kiểu được phân tích sau khi các widget mà nó định kiểu đã được import**. `Widget.border` (`single`, `double`, ...) và `Widget.caret` (hình dạng con trỏ) được khai báo trên mọi widget.

## Trong markup

Khối `style:` của một thành phần là style nội tuyến của nó, theo đúng ngữ pháp giá trị của bảng định kiểu, kể cả biến:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Nạp bảng định kiểu và chủ đề

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) đọc một bảng định kiểu; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) và [`load(pairs)`](../../reference/navkit/stylesheet.md#load) gộp nhiều bảng theo thứ tự. Biến từ tất cả các bảng được gộp trước, bảng sau thắng, nên một chủ đề là một bảng định kiểu gồm các định nghĩa biến, được nạp sau các quy tắc.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Một widget có thể mang bảng định kiểu riêng trong [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet); khi đó bảng này chi phối widget và cây con của nó thay cho bảng của ứng dụng.

Các quy tắc của Navigator nằm trong `navigator/styles/navigator.nss` (cùng với `attributes.nss`); mỗi chủ đề trong `navigator/styles/themes/` định nghĩa các biến. `load_scheme(theme)` trong `navigator/lib/appearance/scheme.py` import các widget và đọc chúng theo thứ tự:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` chọn một chủ đề khi khởi động và `--list-themes` liệt kê tên chúng; các bảng màu của người dùng từ *Tùy chọn > Màu sắc* và các chủ đề đã lưu nằm cạnh `navigator.ini`.
