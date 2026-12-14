<!-- source: ab11515117ab -->
# CheckBoxes

一列彼此独立的开/关复选框，相当于 Turbo Vision 的 `TCheckBoxes`。它的 `value` 是一个数，每个项目占一位，所以三个复选框中第一个和最后一个被勾选时读作 `0b101`。它是一个 [Cluster](cluster.md)，和 [RadioButtons](radio-buttons.md) 一样。

![对话框中的三个复选框，第一个和最后一个已勾选，中间一个处于混合状态](../../en/widgets/shots/check-boxes.svg)

## 在标记中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

勾选的初始值从 Python 以数字给出：`dialog.options.value = 0b101`。

## 在 Python 中

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

按位或按标题读回：

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` 把一个复选框显示为 `[?]`，既非开也非关：一个对话框同时作用于几个状态不一致的对象时就是这样。这样的位在 `value` 中是关的。按一下它变为开；`tristate` 中的位还可以再回到 `[?]`。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 各项标题，每个都可带一个 `~A~` 字母。 |
| `value` | `0` | 已勾选的复选框，第 *i* 位对应第 *i* 项。 |
| `mixed` | `0` | 显示为 `[?]` 的复选框。 |
| `tristate` | `0` | 按下时可能回到 `[?]` 的复选框。 |
| `sel` | `0` | 键盘所在的项目；移动它不会勾选任何项。 |
| `enable_mask` | `-1` | 可以更改的项目，每项一位；某位清零时该项显示为灰色。 |
| `tooltips` | `[]` | 每个项目的工具提示，与 `items` 一一对应。 |
| `checked` | | 已勾选项目的标题，去掉了 `~` 标记（只读）。 |

超出 `height` 容纳的行数会续到另一列。勾选标记遵循应用程序的 `--marks`（`[X]`、`[■]`……），或样式属性 `look`。

## 按键

| 按键 | 作用 |
|---|---|
| Up, Down, Home, End | 在项目之间移动 |
| Left, Right | 有多列时转到下一列 |
| Space | 勾选或取消勾选该项目 |
| Alt+字母, 字母 | 勾选或取消勾选标题中标出该字母的项目 |

单击会勾选指针下的项目。

## 另请参阅

- [库参考中的 `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md)、[Cluster](cluster.md)、[GroupBox](group-box.md)
- [对话框和控件](../09-dialogs-and-controls.md)
