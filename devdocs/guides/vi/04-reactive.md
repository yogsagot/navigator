<!-- source: 6222934c4d1d -->
# Giá trị phản ứng

Một thuộc tính phản ứng (reactive) trông như một thuộc tính thường nhưng nhớ được ai đã đọc nó. Thay đổi nó, và mọi
thứ dẫn xuất từ nó trở nên lỗi thời; các widget đã vẽ nó sẽ vẽ lại. Tất cả nằm trong
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Khai báo | Là gì |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | một nguồn: giá trị bạn gán |
| [`computed`](../../reference/navkit/reactive.md#computed) | một giá trị dẫn xuất từ các giá trị khác, được tính lại khi đọc sau khi chúng thay đổi |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | một thuộc tính phản ứng của *một thể hiện* đi theo một biểu thức |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | một tác dụng phụ được chạy lại sau khi đầu vào của nó thay đổi |

## `reactive` và `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

Bất kỳ đối tượng nào có `__dict__` đều có thể mang chúng; trên một
[`Widget`](../../reference/navkit/widget.md#widget), thay đổi bất kỳ thuộc tính phản ứng nào cũng yêu cầu vẽ lại. Hãy
cho giá trị mặc định khả biến bằng `factory=`: `entries: list = reactive(factory=list)`.

**Một lần ghi được kiểm tra theo chú thích kiểu (annotation).** `count: int = reactive(0)` từ chối một `str` với
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (một `TypeError`). Chú thích là `Any`, hoặc
không chú thích gì, để bỏ qua việc kiểm tra.

## Tập hợp phải được thay thế

Một thay đổi được nhận ra khi thuộc tính được gán một giá trị *khác*. Sửa một danh sách tại chỗ rồi gán lại nó không
thay đổi gì cả.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Giá trị tính toán không được ghi

Một giá trị tính toán (computed) là thuần túy: nó có thể được chạy lại vào bất cứ lúc nào, kể cả giữa chừng một lần
vẽ. Gán một thuộc tính phản ứng từ bên trong nó sẽ ném
[`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Hãy dùng hiệu ứng cho việc đó.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Ràng buộc

`obj.attr = bind(lambda obj: ...)` làm cho thuộc tính của một thể hiện đi theo một biểu thức. Biểu thức nhận đối
tượng sở hữu thuộc tính; nó chạy lười (lazy) và chỉ chạy lại khi thứ gì nó đã đọc thay đổi. Đây là thứ mà các biểu
thức thuộc tính trong đánh dấu (markup) được biên dịch thành.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Gán một giá trị đè lên một ràng buộc đang hoạt động sẽ ném ngoại lệ.** Hãy gọi `unbind()` trước, hoặc gán một
  `bind()` khác để thay thế nó.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  và [`peek()`](../../reference/navkit/reactive.md#peek) chỉ định thuộc tính bằng thuộc tính lớp của nó
  (`Widget.width`), không phải bằng một chuỗi.
- `bind()` trên một thuộc tính không phản ứng chỉ đơn giản được lưu lại: không có gì đi theo. Repr của nó,
  `<unassigned binding ...>`, để lộ điều đó.
- Một thuộc tính mà chính widget điều hướng, chẳng hạn `path` của bảng tệp, không thể bị ràng buộc: nó được gán khi
  người dùng di chuyển. Thay vào đó hãy cho nó một giá trị ban đầu.

## Hiệu ứng

Một hiệu ứng (effect) chạy một lần ngay lập tức (đó là cách nó biết mình đọc những gì), rồi chạy lại sau khi bất kỳ
giá trị nào trong số đó thay đổi. Nó chạy **sau lô sự kiện, trước khi vẽ**, không bao giờ giữa chừng một trình xử lý.
Nó có thể gán, đọc đĩa qua một luồng, hay làm bất cứ điều gì khác.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

**Hiệu ứng thuộc về `mounted()`** với mọi widget có thể bị gỡ ra rồi đặt lại:
[`remove()`](../../reference/navkit/widget.md#widgetremove) hủy các hiệu ứng của toàn bộ cây con, và một widget được
đặt lại sẽ được gắn lần nữa. `effect()` trả về một handle mà `dispose()` của nó dừng hiệu ứng sớm hơn.

Hãy dùng [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) để đọc một giá trị bên trong hiệu ứng mà
không phụ thuộc vào nó, thường là thuộc tính mà hiệu ứng sắp gán.

## Kiểm thử không cần ứng dụng

Khi không có vòng lặp nào chạy, không gì xả các hiệu ứng đang xếp hàng. Một bài kiểm thử thay đổi trực tiếp một mô
hình (model) thì gọi [`settle()`](../../reference/navigator/testing.md#settle) trước khi khẳng định.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
