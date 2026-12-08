<!-- source: 720aa5a61f92 -->
# Sự kiện, lệnh và phím

Dữ liệu nhập đi xuống tới widget đang có tiêu điểm (focus); các sự kiện của chính một widget đi ngược lên từ nó. Lệnh là một sự kiện người dùng yêu cầu, bằng phím, menu hoặc nút, bất kể bàn phím đang ở đâu.

## Sự kiện và trình xử lý của chúng

Một [`Event`](../../reference/navkit/events.md#event) là một dataclass bất biến (frozen). Tên trình xử lý của nó được suy ra từ tên lớp: bỏ `Event`, chuyển phần còn lại sang snake_case, thêm tiền tố `on_`.

| Sự kiện | Trình xử lý |
|---|---|
| `KeyEvent` | `on_key` |
| `MouseClickEvent` | `on_mouse_click` |
| `DoubleClickEvent` | `on_double_click` |
| `PasteEvent` | `on_paste` |
| `ClickEvent` (của bạn) | `on_click` |
| `MakeDirectory` (một lệnh) | `on_make_directory` |

Mọi trình xử lý đều là `async def` và trả về `True` khi nó đã xử lý xong sự kiện.

## Phát sự kiện của riêng bạn

Khai báo sự kiện, liệt kê nó trong `emits` của widget, rồi phát nó bằng [`emit()`](../../reference/navkit/widget.md#widgetemit). Sự kiện đi tới chính widget đó, rồi tới từng tổ tiên của nó, rồi tới ứng dụng, và dừng ở trình xử lý đầu tiên trả về `True`.

```python
from dataclasses import dataclass

from navkit.events import Event


@dataclass(frozen=True, slots=True)
class PickedEvent(Event):  # handled by on_picked
    name: str
```

<!-- test -->
```python
from navkit.application import Application
from navkit.events import Event, KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class PickedEvent(Event):  # no fields, so no @dataclass needed
    pass


class Chooser(Widget):
    emits = (PickedEvent,)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    async def on_key(self, event):
        if event.matches("enter"):
            await self.emit(PickedEvent())
            return True
        return False


class Window(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.picked = 0
        self.chooser = self.add(Chooser())

    async def on_picked(self, event):
        self.picked += 1
        return True


window = Window()
app = Application(window, terminal=FakeTerminal())
window.chooser.focus()
run_app(app, [KeyEvent("enter")])
assert window.picked == 1
```

Markup nối sự kiện của một widget con với một phương thức qua id của nó: `on_<id>_<event>` (xem [Ngôn ngữ `.nml`](07-nml-syntax.md)).

## Lệnh

Một [`Command`](../../reference/navkit/commands.md#command) là một sự kiện có `title` dùng cho menu và thanh phím. Nó được phát từ widget đang có tiêu điểm ra ngoài, nên **widget gần nhất có trình xử lý sẽ chạy nó**, bất kể ai đã gán phím.

```python
from dataclasses import dataclass

from navkit.commands import Command


class MakeDirectory(Command):
    title = "Make directory"
    key_title = "MkDir"  # shorter, for the key bar


@dataclass(frozen=True, slots=True)
class GoTo(Command):  # a command with fields is a dataclass
    title = "Go to"
    line: int = 0
```

## Bảng phím

`keys` của một widget ánh xạ các đặc tả phím (key spec) tới lệnh. Khi một phím tới một widget nằm trên đường tiêu điểm, bảng của widget đó được tra trước `on_key` của nó. Các bảng được gộp dọc theo cây kế thừa lớp, phím tắt của lớp con thắng.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Save(Command):
    title = "Save"


class Editor(Widget):
    keys = {"ctrl+s": Save, "f2": Save}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.saved = 0
        self.modified = False

    def refusal(self, command):
        if isinstance(command, Save) and not self.modified:
            return "Nothing to save"
        return ""

    async def on_save(self, command):
        self.saved += 1
        self.modified = False
        return True

    async def on_key(self, event):
        if event.is_printable:
            self.modified = True
            return True
        return False


editor = Editor()
app = Application(editor, terminal=FakeTerminal())
editor.focus()
run_app(app, [KeyEvent("f2"), KeyEvent("a", "a"), KeyEvent("s", ctrl=True)])
assert editor.saved == 1  # the first F2 found Save disabled, so the key fell through
assert not app.command_enabled(Save)
```

- **Đặc tả phím** viết chữ thường, các phím bổ trợ theo thứ tự `ctrl+alt+shift+super`; dấu cách là `space`, `+` là `plus`. Một tổ hợp liên tiếp (chord) là các phím cách nhau bởi một khoảng trắng: `"ctrl+k b"`. Một đặc tả không thể khớp với phím nào sẽ bị từ chối ngay khi lớp được tạo.
- **Lệnh không ai xử lý sẽ bị vô hiệu hóa**, và phím của lệnh bị vô hiệu hóa đi tiếp như thể chưa được gán.
- **Trình xử lý gần nhất quyết định.** Ghi đè [`refusal(command)`](../../reference/navkit/widget.md#widgetrefusal) để nói lý do không cho chạy (một mục menu hoặc mục thanh phím bị làm mờ hiển thị lý do đó dưới dạng tooltip); [`enables()`](../../reference/navkit/widget.md#widgetenables) là `not refusal(...)`.
- [`checks(command)`](../../reference/navkit/widget.md#widgetchecks) trả về `True`/`False` cho một công tắc bật/tắt, mà menu hiển thị bằng dấu tích; `None` cho mọi thứ khác.
- Hãy đọc những giá trị này từ trạng thái phản ứng (reactive): menu và thanh phím hỏi chúng ở mỗi khung hình.

Trong markup, bảng phím là một khối `keys:` trên gốc:

```nml
from navkit.widget import Widget
from navml.widgets.dialog.commands import Cancel, Default

Picker(Widget):
    keys:
        escape: Cancel
        enter: Default
```

## Bảng phím của ứng dụng

`Application.keys` được tra trước mọi widget, dành cho những phím phải hoạt động ở bất cứ đâu, và **đứng sang một bên khi đang có một hộp modal**. `on_key` của chính ứng dụng nhận phím sau bảng đó và trước các widget.

```python
from navkit.application import Application
from navkit.commands import Command


class Quit(Command):
    title = "Quit"


class MyApp(Application):
    keys = {"alt+x": Quit, "f10": OpenMenu}

    async def on_quit(self, command):
        self.exit()
        return True
```

## Chạy một lệnh từ mã

[`run_command(binding, start=None)`](../../reference/navkit/app/input.md#inputrun_command) yêu cầu một lệnh như thể phím của nó vừa được nhấn; các mục menu và nút trên thanh phím gọi nó. [`command_enabled()`](../../reference/navkit/app/input.md#inputcommand_enabled) và [`command_checked()`](../../reference/navkit/app/input.md#inputcommand_checked) trả lời những gì menu cần hiển thị.

```python
async def on_mouse_click(self, event):
    if event.action == "press":
        await self.application.run_command(GoTo(line=1))
        return True
    return False
```

## Thanh phím

Thanh phím của Navigator được đọc ra từ các phím tắt: [`app.bindings()`](../../reference/navkit/app/input.md#inputbindings) là mọi phím yêu cầu một lệnh tính từ chỗ bàn phím đang ở, gần nhất trước. [`key_label()`](../../reference/navkit/commands.md#key_label) viết một phím ra để hiển thị, và [`key_for()`](../../reference/navkit/commands.md#key_for) tìm phím chạy một lệnh.

<!-- test -->
```python
from navkit.application import Application
from navkit.commands import Command, key_for, key_label
from navkit.widget import Widget


class View(Command):
    title = "View"


class Edit(Command):
    title = "Edit"


class Files(Widget):
    keys = {"f3": View, "f4": Edit}

    async def on_view(self, command):
        return True


files = Files()
app = Application(files)
files.can_focus = True
files.focus()
assert {key: type(command) for key, command in app.bindings().items()} == {"f3": View, "f4": Edit}
assert app.command_enabled(View) and not app.command_enabled(Edit)  # nobody handles Edit
assert key_label(key_for(app, View)) == "F3"
```

Vậy thanh phím hiển thị *F3 View* đầy đủ và *F4 Edit* bị làm mờ. Những phím một widget nhận mà không cần bảng (phím Space của một danh sách, các phím mũi tên của một chế độ) được [`key_hints()`](../../reference/navkit/widget.md#widgetkey_hints) đưa cho thanh phím dưới dạng các cặp `(label, caption)`. Mọi gợi ý phím đều thuộc về thanh phím, không bao giờ nằm trong khung của cửa sổ.
