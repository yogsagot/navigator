<!-- source: 1cf80c3f3072 -->
# Dialog

一个带边框、居中的模态框，有一排按钮，并给出一个回答：即 Turbo Vision 的 `TDialog`。本展示厅中的其他控件通常都放在对话框里。对话框就是带按钮的 [Modal](modal.md)。

![一个询问是否删除文件的对话框，带 Yes 和 No 按钮](../../en/widgets/shots/dialog.svg)

## 在标记中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## 运行它并读取回答

`execute(app)` 显示对话框，并在它关闭时给出回答。处理函数从不 await 它：而是启动一个去 await 的任务，否则帧循环会死锁。

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

回答什么取决于按钮行；OK 回答 `accept()` 返回的任何值：

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `title` | `""` | 上边框上的标题。 |
| `buttons` | `"ok-cancel"` | 按钮行：`ok`、`ok-cancel`、`ok-cancel-help`、`yes-no`、`yes-no-cancel` 或 `none`。 |
| `prompt` | `""` | 按钮上方的一行文本。 |
| `modal_width`、`modal_height` | `50`、`10` | 它要求的大小；对话框居中显示。 |
| `first_focus` | `None` | 键盘首先进入的控件。 |
| `help_topic` | `""` | 键盘在对话框内时 F1 显示的内容。 |
| `closable` | `True` | 是否绘制 `[■]` 角标，以及点击它是否关闭对话框。 |
| `close_on_outside_click` | `False` | 在对话框外点击是否像 Esc 一样取消它。 |
| `buttons_row` | 它自己的 | 对话框自己的按钮，在 Tab 顺序中排在最后；用 `buttons: "none"` 列出你自己的按钮。 |

| 回答 | 按钮行 |
|---|---|
| `accept()` / `None` | OK / Cancel 或 Esc |
| `True` / `False` / `None` | Yes / No / Cancel 或 Esc |

## 按键

| 按键 | 作用 |
|---|---|
| Tab, Shift+Tab | 下一个或上一个控件；对话框的按钮排在最后 |
| Alt+字母 | 标题中用 `~` 标出该字母的控件 |
| Enter | 默认按钮（OK、Yes） |
| Esc | 取消：对话框回答 `None` |

## 另请参阅

- [库参考中的 `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md)、[ButtonRow](button-row.md)、[GroupBox](group-box.md)
- [对话框和控件](../09-dialogs-and-controls.md)
