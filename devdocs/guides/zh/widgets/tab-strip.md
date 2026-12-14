<!-- source: 2c764be8188a -->
# TabStrip

一排标签页，每个文档一个，各带自己的关闭标记：即编辑器窗口在文本上方显示的那种。与 [TabView](tab-view.md) 不同，它不拥有任何页面。它保存标题，并以事件的形式说明鼠标请求了什么；由它所在的窗口来切换、关闭和重新排列文档。

![一个带一排三个标签页的窗口，第二个标记为未保存](../../en/widgets/shots/tab-strip.svg)

## 在标记中

`items` 是一个由 `TabItem` 组成的元组，从 Python 中设置；标记负责放置标签条并处理其事件。

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## 在 Python 中

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `()` | 从左到右的标签页，以 `TabItem` 表示。要修改它，就替换这个元组。 |
| `current` | `-1` | 当前标签页的索引；`-1` 表示没有。 |
| `first` | `0` | 可见的第一个标签页，用于一排过长、超出宽度的标签页。 |

`TabItem` 包括 `caption`、`marked`（未保存：名称前有一个 `☼`）和 `tooltip`。

部件：`::tab`（当前标签页带 `:selected`）、`::close`、`::mark`、`::arrow`。

| 方法 | 作用 |
|---|---|
| `reveal(index)` | 滚动，使标签页 *index* 可见 |
| `scroll(delta)` | 把这一排移动 *delta* 个标签页 |
| `tab_at(x)` | 第 *x* 列下的标签页 |

## 事件

| 事件 | 时机 | 处理函数 |
|---|---|---|
| `TabSelected(index)` | 按下一个标签页 | `on_tab_selected` |
| `TabClosing(index)` | 点击它的 `×` | `on_tab_closing` |
| `TabMoved(old, new)` | 按住的标签页被拖过相邻标签页的一半 | `on_tab_moved` |

右键单击会打开一个包含 *关闭*、*全部关闭* 和 *关闭其他* 的菜单，它们从标签条向外请求命令 `CloseTab`、`CloseAllTabs` 和 `CloseOtherTabs`（`navml.widgets.tab_strip.commands`）：由窗口处理这些命令。对于一排过长、超出宽度的标签页，滚轮和箭头会滚动它。

## 另请参阅

- [库参考中的 `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md)、[WindowStrip](window-strip.md)、[Window](window.md)
- [事件、命令和按键](../05-events-commands-keys.md)
