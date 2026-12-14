<!-- source: 579f523063ca -->
# GridLayout

把子控件放进大小相等的单元格中，宽度为固定的列数，逐行填充。它本身不绘制任何东西，只负责放置子控件，所以这里展示的是它在对话框中容纳一组按钮组成的小键盘。

![一个对话框，九个按钮排成三乘三的网格](../../en/widgets/shots/grid-layout.svg)

## 在标记中

子控件不写 `x`、`y` 或尺寸：布局给每个子控件一个单元格。布局本身像对话框的其他子控件一样放置。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## 在 Python 中

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

之后添加的子控件（`keys.add(...)`）或被隐藏的子控件（`button.visible = False`）会让其余子控件重新排列：隐藏的子控件不占单元格。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `columns` | `1` | 每行多少个单元格。行数由可见子控件的需要决定。 |
| `spacing` | `0` | 两列之间以及两行之间的空白单元数。 |

每一列一样宽，每一行一样高；除不尽剩下的单元归最后几列和几行。没有跨列跨行，也没有按列设置的尺寸，子控件的 `basis` 和 `grow` 提示会被忽略。

## 另请参阅

- [库参考中的 `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md)、[VerticalLayout](vertical-layout.md)、[DockLayout](dock-layout.md)、[StackLayout](stack-layout.md)
- [对话框和控件](../09-dialogs-and-controls.md#布局)
