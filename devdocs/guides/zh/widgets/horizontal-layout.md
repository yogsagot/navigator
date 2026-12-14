<!-- source: c5561b764015 -->
# HorizontalLayout

子控件从左到右并排，每个都和布局一样高。布局计算出每个子控件的宽度，所以它的子控件不带 `x`、`width` 或 `anchors`：每个子控件用样式提示 `basis` 和 `grow` 申请空间。布局本身什么也不绘制。

![一个搜索行：一个标签、一个占据剩余空间的输入行和一个按钮](../../en/widgets/shots/horizontal-layout.svg)

## 在标记中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

拉宽对话框时，只有输入行会变宽。什么也没声明的子控件具有 `grow: 1`，与兄弟控件平分剩下的空间。样式表规则可以一次为整个类声明：`Dialog Button { basis: 10; grow: 0 }`。

每个子控件都和布局一样高。这一行只有一行高，所以按钮是 `flat` 的，因为按钮的阴影需要第二行。

## 在 Python 中

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

对于已经创建好的控件，`merge_style({"basis": 10, "grow": 0})` 把这些提示加到它已有的样式上。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `spacing` | `0` | 两个可见子控件之间的空单元格数。 |
| `justify` | `"start"` | `start`、`center` 或 `end`：当没有子控件会伸展、且它们填不满这一行时，子控件放在哪里。 |

每个子控件带有两个由布局读取的样式提示：

| 提示 | 默认值 | 说明 |
|---|---|---|
| `basis` | `0` | 子控件申请的单元格数，按顺序最先分配。 |
| `grow` | `1` | 在每个 basis 都分配之后，它在剩余空间中所占的份额；`0` 让它保持在 basis 大小。 |

隐藏的子控件既得不到空间，也不占间距。更改子控件的样式或隐藏它都会让其余子控件重新排列。

## 另请参阅

- [库参考中的 `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md)、[GridLayout](grid-layout.md)、[DockLayout](dock-layout.md)、[Field](field.md)
- [对话框和控件](../09-dialogs-and-controls.md#布局)
