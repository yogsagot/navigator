<!-- source: 5b7e60cc24ee -->
# ListViewer

带光标的滚动列表，有自己的边框：Turbo Vision 的 `TListViewer`。它自己绘制各行，所以一行可以是任何值，但绝不是控件；列表长于可显示的行数时，右边框上会出现滚动条。[TreeView](tree-view.md)、[FileList](file-list.md) 和 [HistoryList](history-list.md) 都是这类列表。

![对话框中的配色方案列表，光标位于“nord”](../../en/widgets/shots/list-viewer.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

在对话框中，列表不带自己的边框（`framed: False`），和 DOS Navigator 一样：对话框的边框已经足够，滚动条占据最后一列。`items` 和 `cursor` 只设初值，从不绑定：列表自己移动光标，而列表要被替换而不是原地修改，才算发生了变化（`schemes.items = [*schemes.items, "ember"]`）。

## 在 Python 中

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` 是光标下的条目（`schemes.selected == "nord"`），空列表中为 `None`。

一行显示什么、边框上的标题以及 Enter 的含义，都是可以重写的方法：

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 列出的内容。只设初值，从不绑定；要修改就替换它。 |
| `cursor` | `0` | 光标所在的行。只设初值，从不绑定。 |
| `scroll` | `0` | 显示的第一行；它自动跟随光标。 |
| `header` | `0` | 保留在上边框下方的行数，用于列标题。 |
| `framed` | `True` | 列表是否绘制自己的边框；关闭时滚动条占据最后一列。 |
| `tooltips` | `[]` | 每个条目一个工具提示，与条目顺序一致。 |
| `page_keys` | `True` | PgUp 和 PgDn 是否翻页；关闭时它们向外传递（给标签视图）。 |
| `error` | `None` | 代替各行显示的消息。 |

只有列表拥有键盘时，才显示光标行。

## 按键

| 按键 | 作用 |
|---|---|
| Up, Down | 上一行或下一行 |
| PgUp, PgDn | 向上或向下一页 |
| Home, End | 第一行或最后一行 |
| Enter | `choose()`：在子类规定之前什么也不做 |

单击移动光标，按住按钮拖动光标，越过边缘时会滚动；双击即 `choose()`；滚轮滚动三行。

## 另请参阅

- [库参考中的 `ListViewer`](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md)、[FileList](file-list.md)、[HistoryList](history-list.md)、[ScrollBar](scroll-bar.md)
- [对话框和控件](../09-dialogs-and-controls.md)
