<!-- source: 6b5688c2e2ed -->
# Hộp thoại và điều khiển

Hộp thoại là một [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): một hộp modal có khung, đặt
ở giữa màn hình, với một hàng nút và một câu trả lời. Trang này dựng một hộp thoại, chạy nó và đọc câu trả lời của nó.

## Hộp thoại trong đánh dấu

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` đặt kích thước của hộp; lớp cơ sở căn nó vào giữa.
- Không có dòng `buttons:` thì hộp thoại hiển thị OK và Hủy ở dưới cùng.
- Tab đi qua các điều khiển (control) theo thứ tự trong cây, các nút riêng của hộp thoại ở cuối. Alt+chữ cái đưa tới
  điều khiển có nhãn đánh dấu chữ cái đó bằng `~`.

## Điều khiển

| Điều khiển | Chứa gì |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, ngắt dòng khi có `wrap: True`; không bao giờ nhận tiêu điểm |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | một nhãn mà chữ cái `~X~` của nó đưa tiêu điểm tới `link` của nó |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | một dòng văn bản, `value`; `password: True` hiển thị `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | một `Label`, một `InputLine` và một nút lịch sử tùy chọn trên một hàng; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` là một tập bit, bit *i* ứng với mục *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` là chỉ số được chọn |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; phát ra `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` và một `cursor` |

Các điều khiển một hàng (`Label`, `InputLine`, `Field`, `StaticText`) mặc định cao một hàng; đừng viết `height: 1` cho
chúng.

### Lịch sử

`history_id` trên một `Field` thêm một nút `▐↓▌` thả xuống những dòng đã gõ trước đó vào các trường có cùng id. OK ghi
lại dòng đó; Hủy thì không. Id là chuỗi thông thường, dùng chung giữa các hộp thoại:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Muốn một danh sách cố định thay cho lịch sử: đặt `choices` của trường từ Python (`self.target.choices = ["/", "/tmp"]`).

## Nút

`buttons:` chọn hàng nút mà hộp thoại hiển thị:

| `buttons` | Hàng nút | Trả lời |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (mặc định) | OK, Hủy | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Hủy, Trợ giúp | như trên |
| `"yes-no"` | Có, Không | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Có, Không, Hủy | `True`, `False`, `None` |
| `"none"` | không có gì | tùy các nút riêng của hộp thoại |

Nút khác: viết `buttons: "none"`, đặt các nút của bạn vào một
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) và liệt kê chúng trong
`buttons_row`, để chúng đứng cuối trong thứ tự Tab.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` là nút mà Enter nhấn, bất kể tiêu điểm đang ở đâu.
- `command:` khiến nút yêu cầu một lệnh, như phím của lệnh đó sẽ làm, thay vì phát ra một cú nhấp.
- `prompt` là thông báo phía trên các nút; nó chỉ hiển thị khi không rỗng.

## Chạy một hộp thoại

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) hiển thị hộp thoại và trả về
câu trả lời của nó khi nó đóng. **Trình xử lý khởi động nó rồi trả về; không bao giờ await nó**, vì trình xử lý đang giữ
vòng lặp sự kiện vốn phải vẽ hộp thoại. `execute()` ném ngoại lệ nếu bạn thử.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Hộp thông báo không cần tài liệu đánh dấu riêng:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Hộp thoại dựng bằng Python, chạy không màn hình

Cách này cũng chạy được mà hoàn toàn không có đánh dấu. Các con của một hộp thoại giữ nguyên hình học được trao cho
chúng:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Kiểm tra hợp lệ

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) được hỏi trước khi OK đóng hộp thoại.
Trả về False để giữ hộp thoại mở với những gì người dùng đã gõ; tự bạn phải nói lý do.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Hỏi trước khi bị bỏ qua (Esc, biểu tượng đóng, một cú nhấp ra ngoài) là
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) và
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), cùng cặp mà cửa sổ có
(xem [Cửa sổ và menu](10-windows-and-menus.md#hỏi-trước-khi-đóng)).

Từ Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) đóng hộp thoại với câu
trả lời đó.

## Bốn quy tắc

- **Trình xử lý khởi động hộp thoại; nó không chờ hộp thoại.** `self.spawn(self.work())`, rồi
  `await dialog.execute()` bên trong `work`.
- **Hình học của hộp thoại được ràng buộc.** Đặt `modal_width`/`modal_height`, không bao giờ `width`/`height`: một kích
  thước viết cứng sẽ bị ghi đè thành toàn màn hình khi hộp thoại hiển thị, và gán đè lên ràng buộc của lớp cơ sở sẽ ném
  ngoại lệ.
- **Các điều khiển của hộp thoại dẫn xuất đứng sau các nút của lớp cơ sở trong cây.** `Dialog` chuyển các nút riêng
  của nó xuống cuối thứ tự Tab; hộp thoại có nút riêng thì liệt kê chúng trong `buttons_row`.
- **Hiệu ứng (effect) đặt trong `mounted()`, không phải `__init__`**, vì hộp thoại bị gỡ khi đóng và việc đó hủy bỏ
  chúng.

## Bố cục

Một bố cục sắp đặt các con của nó; chúng không nhận `x`/`y`/`anchors`. Mỗi con xin chỗ bằng gợi ý kiểu: `basis` (số
ô), `grow` (phần chia của chỗ còn lại, mặc định 1).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` và `StackLayout` nằm trong `navml/widgets/layout/`.
