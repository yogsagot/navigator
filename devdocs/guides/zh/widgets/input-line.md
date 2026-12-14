<!-- source: c5da391243bf -->
# InputLine

一行带插入符的可编辑文本：即 Turbo Vision 的 `TInputLine`。它通常位于对话框中，常常在 [Field](field.md) 里面，后者为它加上标题和历史按钮。

![对话框中的一个输入行，内容为 "readme.txt"](../../en/widgets/shots/input-line.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` 只赋初值，从不绑定：控件在每次按键时都会给它赋值。从 Python 中（`dialog.new_name.value = "readme.txt"`）或作为构造函数的关键字参数给出起始文本。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

在 `accept()` 中或对话框回答之后读回文本：`name.value`。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `value` | `""` | 文本。只赋初值，从不绑定。 |
| `max_length` | `0` | 它接受的最长文本；`0` 表示没有限制。 |
| `password` | `False` | 把每个字符都显示为 `*`，并且不复制其中任何内容。 |

## 按键

| 按键 | 作用 |
|---|---|
| Left, Right, Home, End | 移动插入符；Ctrl+Left/Right 按单词移动；加 Shift 则选择 |
| Backspace, Delete | 删除一个字符或所选内容 |
| Ctrl+Insert, Ctrl+C | 复制所选内容 |
| Shift+Insert, Ctrl+V | 粘贴 |
| Down | 当该行有历史时，展开历史 |

按下鼠标会把插入符放到指针下方，拖动会选择，双击会选择一个单词。

## 另请参阅

- [库参考中的 `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md)、[MaskedLine](masked-line.md)、[HexLine](hex-line.md)
- [对话框和控件](../09-dialogs-and-controls.md)
