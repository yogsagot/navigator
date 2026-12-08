<!-- source: a4f4642c6a46 -->
# Ngôn ngữ `.nml`

Một tài liệu `.nml` khai báo một lớp widget: các thuộc tính của nó, các widget con và cách chúng được đặt, và những phản ứng một dòng với sự kiện. Bước build biến nó thành Python (xem [Thành phần](08-components.md)). Cú pháp dựa trên thụt lề, giống của Kivy; mô hình là của QML: một cây widget mà giá trị thuộc tính là các biểu thức luôn được cập nhật.

## Một tài liệu hoàn chỉnh

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Từ trên xuống: các lệnh import Python, một chú thích tài liệu `#:`, khối gốc nêu tên lớp và lớp cơ sở của nó, một thuộc tính được khai báo, ba dòng đặt các thuộc tính mà lớp cơ sở khai báo, rồi ba widget con, mỗi con là một khối riêng.

## Quy tắc từ vựng

- Khối được tạo bằng thụt lề, bằng dấu cách. Ký tự tab là lỗi.
- Một dòng kết thúc bằng `:` và không có gì sau đó sẽ mở một khối.
- Một dòng logic chỉ tiếp tục khi còn một dấu ngoặc đang mở, như trong Python.
- `#` chỉ bắt đầu một chú thích khi theo sau nó là dấu cách, cuối dòng hoặc `:`, nên `#1e1e2e` trong một khối `style:` là một màu.
- Các dòng `#:` ngay phía trên một khai báo, một dòng thuộc tính hoặc một widget con là tài liệu của nó. Trình sinh mã chép chúng vào Python mà nó viết ra.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Import và khối gốc

Một tài liệu nêu tên các kiểu của nó bằng các dòng `from ... import ...` thông thường của Python, được chép nguyên văn vào module được sinh ra. `import *` và `from __future__` bị từ chối.

Phần đầu của khối gốc nêu tên lớp. `Name(Base):` dẫn xuất từ một lớp đã import; `Name:` trơn dẫn xuất từ [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Khối gốc không nhận `id`: nó là `root` trong mọi biểu thức.
- Hãy viết `Banner:` trơn, đừng bao giờ viết `Banner(Widget):`; một lớp cơ sở được nêu tên phải được import.
- Kiểu của một widget con phải khởi tạo được mà không cần đối số: một khối con được biên dịch thành `Type(parent=self)`.

## Widget con và id

Một phần đầu viết hoa bên trong một khối là một widget con. Một `id` biến nó thành thuộc tính của gốc, truy cập được từ mọi biểu thức trong tài liệu và từ nửa Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Một id là duy nhất trong tài liệu và không được che một thuộc tính của gốc (`name` là `Widget.name`, nên nó bị từ chối).
- Trong Python, widget con là `prompt.query`.

## Dòng thuộc tính

`name: expression` đặt một thuộc tính. Một biểu thức đọc bất cứ thứ gì phản ứng sẽ trở thành một **ràng buộc**: nó được tính lại mỗi khi thứ nó đã đọc thay đổi.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Các tên trong một biểu thức được phân giải theo thứ tự này:

| Tên | Nghĩa |
|---|---|
| `self` | widget chứa dòng đó |
| `parent` | widget cha của widget đó |
| `root` | thành phần mà tài liệu khai báo |
| một thuộc tính của chính widget (`width`, `text`) | thuộc tính đó |
| một `id` | widget con đó của gốc |
| mọi thứ khác | một tên toàn cục: một hàm dựng sẵn (builtin) hoặc một import |

Một tên trơn trước hết là thuộc tính của chính widget: dưới một `Label`, `text` là chú thích của nhãn ngay cả khi có một `id: text`. Hãy viết `root.text` để tới widget con.

Một dòng không đọc gì phản ứng là một phép gán thường (`width: 11`). Một dòng đọc một module hoặc đối tượng đã import (`SETTINGS.interface.clock`) thì được ràng buộc, vì thứ đó có thể thay đổi.

## Đặt một lần: `name = expression`

`=` thay cho `:` tính biểu thức một lần, trong lúc widget được dựng, và gán kết quả. Hãy dùng nó cho một thuộc tính mà chính widget thay đổi về sau (đường dẫn của một bảng tệp, hình chữ nhật của một cửa sổ), điều mà một ràng buộc sẽ cấm.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Gán đè lên một ràng buộc đang hoạt động sẽ ném ngoại lệ, nên bất cứ thứ gì điều hướng một thuộc tính đều không được ràng buộc nó.

## Khai báo

Năm dòng chỉ thị khai báo các thứ trên lớp của gốc. Tất cả đều là dòng của khối gốc.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Giá trị của `property` là biểu thức; kiểu được suy ra từ giá trị mặc định.
- Giá trị của `style_property` là giá trị của bảng định kiểu, không phải Python: `auto | none`, `0`, `true`.
- Đích của `alias` là `id.attribute`, sâu một cấp. Một ràng buộc được gán qua một bí danh (alias) được tính theo widget đặt bí danh.
- `class` phải nêu tên một thuộc tính mà lớp cơ sở đã có, và giá trị của nó chỉ được dùng các import.
- `event Submitted` thêm cho lớp một mục `emits` và một tên trình xử lý, `on_submitted`. Một sự kiện mà nửa Python phát ra thì được khai báo trong Python, không bao giờ ở cả hai.

## Trình xử lý

`on_<event>: statement` trên một widget là một trình xử lý một dòng. Đối số duy nhất của nó là `event`; nó luôn tiêu thụ sự kiện. Cho phép dùng `await`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Một dòng chỉ được xử lý một sự kiện mà lớp của widget phát ra (`Button` phát `ClickEvent`, nên dùng `on_click`).
- Bất cứ thứ gì dài hơn một câu lệnh là một phương thức trong nửa Python, mà dòng đó gọi tới.
- Để mở một hộp thoại từ một trình xử lý, hãy giao nó cho `spawn`: `on_click: root.spawn(root.edit_link())`. Không bao giờ await một hộp thoại bên trong trình xử lý.

Mỗi widget con có `id` cũng nhận được một phương thức `on_<id>_<event>` cho mỗi sự kiện mà lớp của nó phát ra. Phương thức được sinh ra không làm gì; hãy ghi đè nó trong nửa Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Một dòng `on_click:` viết rõ trên widget con đó sẽ thay thế đường đi qua `on_browse_click`.

## Dạng widget con nội tuyến

Phần đầu của một widget con có thể mang các thuộc tính của nó dưới dạng đối số từ khóa. Mỗi đối số trở thành dòng thuộc tính mà nó đại diện, nên kết quả giống hệt dạng khối. Vẫn có thể có thân khối theo sau.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Không được dùng trên phần đầu: `id=`, `on_*=`, và các khối (`style`, `keys`, `anchors`, `when`). Khối gốc không có dạng nội tuyến.

## `style:`

Một khối `style:` trên bất kỳ widget nào là một tập khai báo của bảng định kiểu chỉ dành cho widget đó. Nó được kiểm tra lúc build; các `$variables` được phân giải khi chương trình chạy. Xem [Bảng định kiểu](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Chỉ trên gốc: bảng phím của thành phần, từ đặc tả phím tới lệnh.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` là một tổ hợp liên tiếp (chord): hai phím nối tiếp nhau. Xem [Sự kiện, lệnh và phím](05-events-commands-keys.md).

## `commands:`

Chỉ trên gốc: các lệnh mà thành phần này xử lý, mỗi lệnh một câu lệnh. Các dòng `enabled:` và `checked:` dưới một lệnh cho biết khi nào nó có thể chạy và menu có đánh dấu tích cho nó hay không.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Mỗi dòng được biên dịch thành phương thức mà lệnh được chuyển tới (`on_zoom_window`, `on_clear`). Một trình xử lý cần nhiều hơn một câu lệnh, hoặc phải từ chối lệnh, thì ở lại trong Python.

## `anchors:`

Vị trí của một widget, được nói bằng các cạnh. Bước build biến chúng thành các ràng buộc `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Khóa | Nghĩa |
|---|---|
| `left`, `top` | khoảng lùi vào từ cạnh đầu của widget cha |
| `right`, `bottom` | khoảng lùi vào từ cạnh cuối của widget cha; nếu đứng một mình, widget giữ nguyên kích thước |
| `after: id + gap`, `below: id + gap` | cách cạnh cuối của một widget anh em chừng đó |
| `before: id + gap`, `above: id + gap` | dừng trước cạnh đầu của một widget anh em chừng đó |
| một cạnh đầu và một cạnh cuối trên cùng một trục | kéo giãn giữa chúng |
| `fill: N` | cả bốn khoảng lùi |
| `center: horizontal`, `vertical`, `both` | căn giữa trong widget cha |

Một cạnh đã được neo không thể đồng thời được viết thành một dòng thuộc tính. Các widget con của một bố cục được bố cục đặt chỗ và không nhận anchors.

## Khối `when`

`when CONDITION:` chứa các dòng thuộc tính (và tối đa một khối `anchors:`) thay thế các dòng của chính widget khi điều kiện còn đúng. Mỗi dòng mà nó thay thế cũng phải được viết bên ngoài nó.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Khi có nhiều khối `when`: khối đầu tiên có điều kiện đúng sẽ thắng.

## Tên dành riêng

- `self`, `root`, `parent` và `event` có nghĩa trong mọi biểu thức; không id, thuộc tính hay import nào được lấy các tên đó.
- `when` là một từ khóa; không thuộc tính hay id nào được đặt tên như vậy.
- Mọi thứ trình sinh mã viết cho chính nó đều bắt đầu bằng `_`, nên mọi tên khác đều tự do sử dụng.

## Chú thích giao diện được dịch

Một literal chuỗi được truyền cho `text`, `title`, `label_text`, `items` hoặc `prompt` được dịch tự động và theo kịp khi đổi ngôn ngữ. Chuỗi của các thuộc tính khác (`key:`, `history_id:`) là tên và được giữ nguyên như đã viết. Xem [Bản dịch và văn bản từ phải sang trái](13-i18n.md).
