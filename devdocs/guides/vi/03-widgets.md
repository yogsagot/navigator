<!-- source: 80b88576cd08 -->
# Widget

Một [`Widget`](../../reference/navkit/widget.md#widget) là một hình chữ nhật trong một cây. Nó tự vẽ các ô của mình,
có thể nhận bàn phím, và nhận các sự kiện chuột nhắm vào nó. Mọi thứ trên màn hình, từ khung của một hàng trong bảng
tệp cho tới toàn bộ màn hình nền, đều là widget.

## Hình học

`x`, `y`, `width` và `height` là giá trị phản ứng và **tương đối so với widget cha**. Widget gốc nằm ở gốc tọa độ của
màn hình.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Ứng dụng gọi [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) trên widget gốc mỗi khi đổi kích
thước. Theo mặc định, một widget chiếm toàn bộ vùng và chuyển nó cho các widget con, chừa ra mọi cạnh có ràng buộc.
Vì vậy **một widget được đặt từ Python thì ràng buộc các cạnh của nó** thay vì gán chúng, nếu không lần bố cục đầu
tiên sẽ làm nó to bằng widget cha:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) và
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) là cách viết tắt cho [ràng buộc](04-reactive.md);
mọi dạng khác là một `bind()` do bạn tự viết:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Trong đánh dấu (markup), hình học được viết dưới dạng thuộc tính và `anchors:`, và tất cả đều được ràng buộc.

## Vẽ

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vẽ widget nhưng không vẽ các widget con của nó.
[`Surface`](../../reference/navkit/screen.md#surface) phủ đúng vùng của widget, nên hãy vẽ từ `0, 0`; không thể chạm
tới thứ gì bên ngoài.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) tô một hình chữ nhật.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) vẽ một chuỗi và trả
  về số ô đã dùng.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) vẽ một chuỗi với nhiều kiểu,
  cho dưới dạng các cặp `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) vẽ một khung.

**Hãy vẽ văn bản bằng `draw_text`/`draw_runs`, không bao giờ từng ô một.** Chúng sắp xếp chữ Hebrew và Ả Rập, ký tự
rộng và dấu kết hợp, và lật đối xứng trên màn hình từ phải sang trái. Một chú thích có chữ cái được tô sáng là một lời
gọi `draw_runs` duy nhất:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Màu đến từ bảng định kiểu (stylesheet): `self.style` cho widget, `self.part_style("row", selected=True)` cho một phần
(part) có tên mà nó vẽ (xem [Bảng định kiểu](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) vẽ đè lên các widget con, dành cho phần trang
trí phải nằm trên cùng.

## Cây

[`add(child)`](../../reference/navkit/widget.md#widgetadd) thêm widget con vào cuối và trả về nó; widget con cuối cùng
nằm trên cùng. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) tách nó ra cùng mọi thứ bên dưới nó.
`parent` và `children` đúng như tên gọi.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Một widget con cũng có thể nhận widget cha ngay trong hàm khởi tạo: `Label(parent=dialog)`.

## Vòng đời: `mounted()` và `unmounting()`

Một widget được *gắn* (mounted) khi nó nằm trong cây của một ứng dụng
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) được gọi khi nó vừa gia nhập (widget cha trước);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ngay trước khi nó rời đi (widget con trước). Cả hai
đều là phương thức đồng bộ thường.

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Hiệu ứng (effect) cũng được tạo trong `mounted()`; `remove()` hủy chúng (xem [Giá trị phản ứng](04-reactive.md)).

## Tiêu điểm

Phím được gửi tới [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Một widget muốn
nhận phím thì đặt `can_focus = True` và nhận bàn phím bằng
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) di chuyển theo thứ tự tab (các widget hiển thị,
nhận được tiêu điểm, theo thứ tự trong cây).

Một phím đi tới widget giữ tiêu điểm trước, rồi tới từng widget tổ tiên của nó, cho đến khi một trình xử lý trả về
`True`. Khi không có gì giữ tiêu điểm, nó chỉ tới được widget gốc.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Hãy đặt `can_focus` trong `__init__` hoặc bằng đánh dấu, không bao giờ dưới dạng thuộc tính lớp thường: nó sẽ che
khuất thuộc tính phản ứng.

## Phím và chuột

`on_key` nhận một [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` là toàn bộ phím
(`"ctrl+shift+f6"`), `matches()` so sánh với các đặc tả, `char` là văn bản được gõ, `is_printable` cho biết có nên chèn
nó hay không.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` nhận một [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) theo **tọa độ riêng
của widget**. Nó là mọi báo cáo chuột, kể cả di chuyển và con lăn, nên hãy kiểm tra `action` và `button`.
Nhấp đúp tới dưới dạng `DoubleClickEvent` (`on_double_click`) sau lần nhấn của nó; một lần dán dưới dạng `PasteEvent`
(`on_paste`), được đưa qua đường tiêu điểm giống như một phím.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Phím gắn với lệnh là công cụ tốt hơn một `on_key` dài; xem
[Sự kiện, lệnh và phím](05-events-commands-keys.md).

## Widget modal và lớp phủ

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) thêm một widget làm widget con cuối
cùng của widget gốc, nằm trên mọi thứ. Một widget có `modal = True` nhận toàn bộ đầu vào khi đang được gắn: tiêu điểm
ở lại bên trong nó, nhấp chuột bên ngoài không tới được đâu, và bảng phím riêng của ứng dụng đứng sang một bên. Gỡ nó
ra sẽ trả lại tiêu điểm.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Hộp thoại, cửa sổ và menu được xây dựng trên cơ chế này; `Dialog.execute()` của navml tự phủ lên và trả lời khi nó
đóng ([Hộp thoại và điều khiển](09-dialogs-and-controls.md)). Hình học của hộp thoại phải được ràng buộc vì cùng lý do
như của popup ở đây.

## Con trỏ

Con trỏ của terminal chỉ được hiện ở nơi một widget trên đường tiêu điểm yêu cầu.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) trả về `(x, y)` theo tọa độ riêng của
widget, hoặc `None`. Hình dạng của nó là thuộc tính kiểu [`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
