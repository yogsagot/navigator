<!-- source: 150e2eb92d86 -->
# Spacer

空白：一个只用背景填充其区域、别的什么也不做的控件。在布局中它占用剩下的空间，把相邻的控件推开。这里它让一排按钮中的 *Help* 位于左边，*OK* 和 *Cancel* 位于右边。

![一个按钮彼此分开的对话框：Help 在左边，OK 和 Cancel 在右边](../../en/widgets/shots/spacer.svg)

## 在标记中

按钮要求自己的宽度（`basis`），不分享剩余空间（`grow: 0`）；间隔控件什么也不说，所以它会伸展。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## 在 Python 中

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## 属性

没有自己的属性。它用解析后样式的背景色绘制，所以样式表规则或 `inline_style` 可以为它着色；在布局中，它接受任何子控件都接受的 `basis` 和 `grow` 提示（除非另有指定，`grow` 为 1）。

`Spacer` 只用 Python 编写：一个带有 `render` 的普通 `Widget` 子类，没有标记的一半。它是只有 Python 的组件的最小示例。

## 另请参阅

- [库参考中的 `Spacer`](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md)、[VerticalLayout](vertical-layout.md)、[ButtonRow](button-row.md)
- [组件](../08-components.md)
