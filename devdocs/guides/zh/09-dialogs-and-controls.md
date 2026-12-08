<!-- source: 6b5688c2e2ed -->
# 对话框和控件

对话框是一个 [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)：一个带边框、居中显示的模态框，带有一行按钮，关闭时给出一个结果。本页构建一个对话框，运行它，并读取它给出的结果。

## 用标记编写对话框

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

- `modal_width`/`modal_height` 决定框的大小；基类负责把它居中。
- 没有 `buttons:` 行时，对话框在底部显示 OK 和 *取消*。
- Tab 按树中的顺序遍历控件，对话框自己的按钮排在最后。Alt+字母会跳到标题中用 `~` 标出该字母的控件。

## 控件

| 控件 | 内容 |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`，设置 `wrap: True` 时自动换行；从不获得焦点 |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | 一个标题，其中的 `~X~` 字母把焦点交给它的 `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | 一行文本，`value`；`password: True` 时显示为 `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | 排成一行的 `Label`、`InputLine` 和可选的历史按钮；`value`、`label_text`、`label_width`、`history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`；`value` 是一个位集合，第 *i* 位对应第 *i* 项 |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`；`value` 是所选项的索引 |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`、`default`、`command`；发出 `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` 和一个 `cursor` |

单行控件（`Label`、`InputLine`、`Field`、`StaticText`）默认高一行；不要在它们下面写 `height: 1`。

### 历史

`Field` 上的 `history_id` 会添加一个 `▐↓▌` 按钮，它下拉列出以前在具有同一 id 的字段中输入过的行。OK 会记录该行，*取消* 不会。id 是普通字符串，在各个对话框之间共享：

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

用固定列表代替历史：从 Python 设置字段的 `choices`（`self.target.choices = ["/", "/tmp"]`）。

## 按钮

`buttons:` 选择对话框显示的那一行按钮：

| `buttons` | 按钮行 | 结果 |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"`（默认） | OK、取消 | `accept()`、`None` |
| `"ok-cancel-help"` | OK、取消、帮助 | 同上 |
| `"yes-no"` | 是、否 | `True`、`False`；Esc 为 `None` |
| `"yes-no-cancel"` | 是、否、取消 | `True`、`False`、`None` |
| `"none"` | 无 | 由对话框自己的按钮决定 |

其他按钮：写 `buttons: "none"`，把自己的按钮放进一个 [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)，并在 `buttons_row` 中列出它们，这样它们就排在 Tab 顺序的最后。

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

- `default: True` 的按钮是无论焦点在哪里，Enter 都会按下的那个按钮。
- `command:` 让按钮像它的按键那样请求一个命令，而不是发出单击事件。
- `prompt` 是按钮上方的消息；只有在它不为空时才显示。

## 运行对话框

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) 显示对话框，并在它关闭时返回其结果。**处理函数启动它然后返回；绝不 await 它**，因为处理函数占用着本该绘制对话框的循环。如果这样做，`execute()` 会抛出异常。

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

消息框不需要单独的文档：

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

## 用 Python 构建并无界面运行的对话框

完全不用标记也一样可以。对话框的子控件保持给定的几何位置：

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

## 验证

在 OK 关闭对话框之前，会先询问 [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid)。返回 False 可让对话框保持打开，保留用户输入的内容；原因由你自己说明。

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

在关闭之前询问（Esc、关闭图标、在外面单击）由 [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) 和 [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) 负责，与窗口所用的是同一对方法（参见 [窗口和菜单](10-windows-and-menus.md#关闭前询问)）。

在 Python 中，[`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) 以该结果关闭对话框。

## 四条规则

- **处理函数启动对话框，而不等待它。** 先 `self.spawn(self.work())`，再在 `work` 中 `await dialog.execute()`。
- **对话框的几何尺寸是绑定的。** 设置 `modal_width`/`modal_height`，绝不设置 `width`/`height`：字面尺寸在对话框显示时会被改写为全屏，而在基类的绑定上赋值会抛出异常。
- **派生对话框的控件在树中位于基类按钮之后。** `Dialog` 会把自己的按钮移到 Tab 顺序的末尾；有自己按钮的对话框在 `buttons_row` 中列出它们。
- **副作用（effect）放在 `mounted()` 中，而不是 `__init__`**，因为对话框关闭时会被移除，这会销毁它们。

## 布局

布局负责放置它的子控件；子控件不带 `x`/`y`/`anchors`。每个子控件用样式提示申请空间：`basis`（单元格数）、`grow`（分得剩余空间的份额，默认为 1）。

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

`HorizontalLayout`、`VerticalLayout`、`GridLayout`、`DockLayout` 和 `StackLayout` 位于 `navml/widgets/layout/` 中。
