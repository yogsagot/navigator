<!-- source: 420e7b47ef62 -->
# StackLayout

每个子控件都占满整个区域，一个叠在另一个之上。子控件的顺序就是它们的叠放顺序：第一个最先绘制。它本身什么也不绘制。绑定其他层的 `visible`，就能一次只显示一层；这里由单选按钮决定栈显示哪个列表。

![一个对话框，两个单选按钮下方是一个列表：栈显示第一个按钮所选的列表](../../en/widgets/shots/stack-layout.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## 在 Python 中

`bind` 就是 `visible: view.value == 0` 这样的标记行编译成的东西：

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

隐藏的层不参与绘制，也不在 Tab 顺序中，所以键盘只会到达显示的那一层。

## 属性

这个布局没有自己的属性，子控件的 `basis` 和 `grow` 提示会被忽略：一层没有份额可要。每个可见的子控件都得到布局的整个矩形。

## 另请参阅

- [库参考中的 `StackLayout`](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md)，它在标签页后面一次显示一页
- [DockLayout](dock-layout.md)、[GridLayout](grid-layout.md)、[HorizontalLayout](horizontal-layout.md)
- [响应式值](../04-reactive.md)
