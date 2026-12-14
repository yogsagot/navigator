<!-- source: 3fe14bd186e9 -->
# TabView

一行标签后面的多个页面，一次显示一页：用于容纳几组设置的对话框。每个子控件都是一个页面，它的标签以页面的 `title` 为标题。`TabPage` 就是仅此而已的页面：一个带标题的容器，其中的控件保留对话框的 id。

![一个有三个标签的对话框，显示其 General 页面](../../en/widgets/shots/tab-view.svg)

## 在标记中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

页面的第一行是标签的基线：从 `y: 1` 或更低处开始排列控件，就像在第一行是边框的对话框中一样。无论控件位于哪个页面，每个 id 都属于对话框（`dialog.temp.value`）。

## 在 Python 中

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

任何控件都可以作为页面：一个带有 `title` 属性的自定义组件和 `TabPage` 一样好用。用 `tabs.select(index)` 切换页面，绝不要给 `current` 赋值：`select` 还会隐藏其他页面并移动键盘焦点。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `current` | `0` | 显示的页面的索引。用 `select()` 修改它。 |
| `side` | `"top"` | `top`：页面上方带框的标签；`left`：页面旁边一列标签；`simple`：横线上方不带框的标题。 |
| `tooltips` | `[]` | 每个标签的工具提示，与页面一一对应。 |
| `joins_frame` | `False` | 标签条的两端是否落在父控件的边框上，以 T 形接头与之相接。 |
| `TabPage.title` | `""` | 页面标签上的标题。 |

样式属性：`border`（`single`）用于标签和基线；部件 `::tab`、`::selected`、`::arrow` 和 `::current`。

| 方法 | 作用 |
|---|---|
| `select(index)` | 只显示第 *index* 页，并让它获得键盘 |
| `pages` | 各个页面，按标签顺序排列 |
| `page_of(widget)` | 某个控件所在的页面 |

## 按键

| 按键 | 作用 |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | 下一页或上一页，在页面上的任何位置都可用（也可用 Ctrl+Tab、Ctrl+Shift+Tab） |
| PgDn, PgUp | 同上，除非拥有键盘的控件自己使用它们 |
| Left, Right, Home, End | 键盘位于标签条上时：切换到另一个标签 |
| Tab | 从标签条进入页面，回到键盘上次在该页面上所处的位置 |

标签条在对话框的 Tab 顺序中排在最后，位于其按钮之后。单击标签即选中它；放不下的标签在 `←` 和 `→` 之间滚动。

## 另请参阅

- [库参考中的 `TabView`](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [库参考中的 `TabPage`](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md)、[Dialog](dialog.md)、[StackLayout](stack-layout.md)
