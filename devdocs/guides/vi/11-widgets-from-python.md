<!-- source: 5d5c54aadec6 -->
# Widget từ Python

Mọi thứ đánh dấu làm được đều có thể làm bằng Python: đánh dấu chỉ sinh ra mã Python. Trang này dựng, thay đổi, ràng
buộc, tìm, đưa tiêu điểm tới và gỡ bỏ widget trong mã, và tổng kết những quy tắc dễ gây lỗi.

## Khởi tạo

Mọi [`Widget`](../../reference/navkit/widget.md#widget) nhận hình học và `parent` của nó dưới dạng đối số từ khóa. Một
thành phần (component) còn nhận mỗi thuộc tính (property) mà nó khai báo:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Mọi con mà đánh dấu của một thành phần dựng ra đều đã có sẵn sau hàm khởi tạo: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Thêm và đặt vị trí

`parent.add(child)` (hoặc `parent=` trong hàm khởi tạo) gắn một widget. Khi được thêm vào một widget đã có trên màn
hình, nó được bố trí và gắn (mount) ngay lập tức.

Một cha là `Widget` thông thường bố trí các con vào đúng kích thước của chính nó, trừ khi một cạnh được **ràng buộc**.
Để tự đặt vị trí một con, hãy ràng buộc nó:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Con của một thành phần đánh dấu (một `Dialog`, một `Window`) giữ nguyên những gì được trao: thành phần không bao giờ
tự bố trí các con của nó.

## Widget của riêng bạn, chạy không màn hình

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- Mọi trình xử lý `on_*` đều là `async def`; trình xử lý đồng bộ bị từ chối ngay khi lớp được tạo.
- Trình xử lý trả về True khi nó đã tiêu thụ sự kiện.
- Một thuộc tính phản ứng (reactive) được ghi ở bất kỳ đâu sẽ vẽ lại mọi thứ đã đọc nó.

## Thay đổi thuộc tính

Gán một thuộc tính phản ứng và mọi thứ đọc nó sẽ đi theo. Có hai điều bị từ chối hoặc bị bỏ sót:

- **Gán đè lên một ràng buộc đang hoạt động sẽ ném ngoại lệ.** Hãy `unbind()` nó trước.
- **Một tập hợp phải được thay thế, không phải sửa đổi tại chỗ**, thì mới được tính là đã thay đổi:
  `w.items = [*w.items, "new"]`, không bao giờ `w.items.append("new")`.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` chỉ định thuộc tính bằng khai báo của nó (`Widget.width`, `Label.text`), không phải bằng một chuỗi.

Ràng buộc **nhường** (yielding) là một giá trị mặc định mà phép gán thông thường thay thế thay vì từ chối. Các nhãn đã
dịch của đánh dấu được ràng buộc theo cách đó, vì thế `dialog.ok.text = "~S~ave"` hoạt động được trên `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Diện mạo của một widget được tạo bằng `inline_style` hoặc `merge_style()`; `style` của nó là giá trị tính toán
(computed) và không thể gán.

## Hiệu ứng thuộc về `mounted()`

Một [`effect`](../../reference/navkit/reactive.md#effect) chạy một hàm ngay bây giờ và chạy lại mỗi khi những gì nó đã
đọc thay đổi. Gỡ một widget sẽ hủy các hiệu ứng của nó, vì vậy widget có thể bị gỡ rồi đặt lại (mọi hộp thoại, mọi cửa
sổ) khai báo chúng trong [`mounted()`](../../reference/navkit/widget.md#widgetmounted), phương thức chạy mỗi lần gắn.
Hãy giải phóng mọi thứ nằm ngoài đồ thị phản ứng (một bộ hẹn giờ, một tiến trình) trong
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Bên ngoài một vòng lặp sự kiện đang chạy, hãy gọi `settle()` từ `navigator.testing` giữa một thay đổi và việc đọc kết
quả của hiệu ứng.

## Tìm widget

Không có ngôn ngữ truy vấn; cây chỉ là các thuộc tính thông thường.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Để tới | Dùng |
|---|---|
| một con trong đánh dấu | `id` của nó dưới dạng thuộc tính: `dialog.ok`, `field.entry` |
| cây | `widget.children`, `widget.parent` |
| ứng dụng | `widget.application` (None cho tới khi được gắn) |
| thứ đang giữ bàn phím | `app.focused` |
| hộp thoại hoặc menu trên cùng | `app.modal` |
| các cửa sổ | `desktop.windows()`, `desktop.active_window` |
| các điều khiển của hộp thoại | `dialog.controls()` |

`Widget.name` là thứ mà bộ chọn (selector) `#name` trong bảng định kiểu khớp với; nó không phải là id.

## Tiêu điểm

[`focus()`](../../reference/navkit/widget.md#widgetfocus) trao bàn phím cho một widget và trả lời liệu có làm được hay
không: widget phải có `can_focus`, đang hiển thị, không bị vô hiệu hóa, đã được gắn, và nằm bên trong hộp thoại trên
cùng nếu có. `app.focus_next()` và `app.focus_next(reverse=True)` là Tab và Shift+Tab.

**Di chuyển tiêu điểm trong cùng lời gọi thay đổi thứ được hiển thị**, không bao giờ từ một hiệu ứng, vốn chỉ chạy sau
khi cả lô sự kiện đã xong:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Hộp thoại hoặc cửa sổ cho biết điều khiển nào nhận bàn phím đầu tiên bằng `first_focus`, trong đánh dấu hoặc dưới dạng
đối số từ khóa.

## Gỡ bỏ

`parent.remove(child)` gỡ (unmount) con và mọi thứ bên dưới nó, chạy `unmounting()` của chúng, hủy các hiệu ứng của
chúng và bỏ tiêu điểm nếu tiêu điểm nằm bên trong. Widget có thể được thêm lại sau.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Đóng cửa sổ và hộp thoại

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Đừng bao giờ tự tay gỡ một hộp thoại hay cửa sổ khỏi cha của nó: `close()` còn trả lời cho bất kỳ ai đang await nó và
kích hoạt cửa sổ kế tiếp.

## Khởi động hộp thoại từ trình xử lý

Trình xử lý await một hộp thoại sẽ làm treo chương trình: nó giữ vòng lặp sự kiện vốn phải vẽ hộp thoại và chuyển phím
tới hộp thoại. Hãy khởi động công việc bằng `spawn` rồi trả về:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` cần một ứng dụng đang chạy; nó ném ngoại lệ trên widget chưa được gắn vào ứng dụng nào.
