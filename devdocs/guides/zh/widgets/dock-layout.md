<!-- source: c47ab470ac06 -->
# DockLayout

子控件停靠在各边，剩下的中间部分被填满。每个子控件用其 `dock` 样式提示说明停靠在哪里，用其 `basis` 说明有多厚。它本身什么也不绘制；这里它在一个对话框中容纳两个列表和两行文本。

![一个对话框：一行停靠在顶部，一行在底部，一个列表在左边，另一个列表填满其余部分](../../en/widgets/shots/dock-layout.svg)

## 在标记中

提示写在子控件的 `style:` 块中。停靠在边上的子控件按出现顺序从剩余区域中切出各自的条带，所以第一个 `top` 在最上面，在它之后的 `left` 从它下方开始。

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## 在 Python 中

同样的提示通过 `merge_style` 给出，可以用映射，也可以用声明字符串：

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## 从每个子控件读取的提示

| 提示 | 默认值 | 说明 |
|---|---|---|
| `dock` | `fill` | `top`、`bottom`、`left`、`right`、`fill` 或 `none`。 |
| `basis` | `0` | 子控件靠边方向的厚度：`top` 和 `bottom` 为行数，`left` 和 `right` 为列数。 |

- 每个 `fill` 子控件得到**同一个**剩余矩形，所以多个这样的子控件就是若干层，后面的绘制在前面的之上；无论它们在子控件中出现在什么位置，都在所有停靠在边上的子控件之后放置。
- `none` 不改动子控件的几何：用于浮在其余内容之上的东西。
- 隐藏的子控件得不到条带，其他子控件占用它的空间。

该布局没有自己的属性。

## 另请参阅

- [库参考中的 `DockLayout`](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md)、[HorizontalLayout](horizontal-layout.md)、[VerticalLayout](vertical-layout.md)、[GridLayout](grid-layout.md)
- [对话框和控件](../09-dialogs-and-controls.md#布局)
