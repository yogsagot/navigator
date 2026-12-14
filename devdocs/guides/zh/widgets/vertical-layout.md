<!-- source: 61af99a2ba22 -->
# VerticalLayout

子控件从上到下依次排列，每个都和布局一样宽。布局计算出每个子控件的高度，所以它的子控件不带 `y`、`height` 或 `anchors`：每个子控件用样式提示 `basis` 和 `grow` 申请空间。布局本身什么也不绘制。

![一列带标签的输入行，底部是一排按钮](../../en/widgets/shots/vertical-layout.svg)

## 在标记中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

除了那个空标签之外，每个子控件都有固定的 basis 和 `grow: 0`，空标签占据剩下的空间：把对话框拉高，按钮仍然留在底部。布局里套布局，就是用行和列搭建一个框的方法。

## 在 Python 中

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `spacing` | `0` | 两个可见子控件之间的空行数。 |
| `justify` | `"start"` | `start`、`center` 或 `end`：当没有子控件会伸展、且它们填不满这一列时，子控件放在哪里。 |

每个子控件带有两个由布局读取的样式提示：

| 提示 | 默认值 | 说明 |
|---|---|---|
| `basis` | `0` | 子控件申请的行数，按顺序最先分配。 |
| `grow` | `1` | 在每个 basis 都分配之后，它在剩余空间中所占的份额；`0` 让它保持在 basis 大小。 |

隐藏的子控件既得不到空间，也不占间距，因此隐藏一个子控件会合上空隙。分不到行的子控件被压缩为零行，而不会挤压它前面的子控件。

## 另请参阅

- [库参考中的 `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md)、[GridLayout](grid-layout.md)、[DockLayout](dock-layout.md)、[StackLayout](stack-layout.md)
- [对话框和控件](../09-dialogs-and-controls.md#布局)
