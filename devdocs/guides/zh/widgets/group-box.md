<!-- source: 9e5d10a7bc22 -->
# GroupBox

围在相关控件周围、带标题的单线边框，就像 DOS Navigator 的“系统信息”画它的框那样：Turbo Vision 中顶边带标签的带框视图。它从不获取键盘；获取键盘的是里面的控件。

![一个标题为 Options 的分组框，围着两个复选框](../../en/widgets/shots/group-box.svg)

## 在标记中

子控件按分组框自己的坐标放置；边框占据每一侧最外面的一行和一列，所以第一个空闲单元格是 `x: 1`、`y: 1`。

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## 在 Python 中

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `title` | `""` | 顶边上的标题，缩进两个单元格，两侧各留一个空格；`~A~` 部分用快捷键颜色绘制。为空时没有标题。 |

| 样式属性 | 默认值 | 说明 |
|---|---|---|
| `border` | `single` | 边框字符：方框字符集之一（`single`、`double`……）。 |

它的部件是 `title` 和 `shortcut`，供样式表为标题及其标记字母着色。

## 另请参阅

- [库参考中的 `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md)、[CheckBoxes](check-boxes.md)、[RadioButtons](radio-buttons.md)
- [样式表](../06-stylesheets.md)
