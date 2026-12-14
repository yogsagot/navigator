<!-- source: f217fd9d443a -->
# WindowStrip

把一个 [Desktop](desktop.md) 的窗口按编号列在一行上，最上面的窗口被标出；单击其中一个会把它提到前面，滚轮则在它们之间逐个切换。Navigator 把它放在菜单栏的右端。窗口少于两个时它什么也不绘制，因为只有一个窗口时它永远不会被挡住。

![一个菜单栏，右端是窗口条，下面是三个窗口](../../en/widgets/shots/window-strip.svg)

## 在标记中

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

窗口条排在菜单栏之后，因此它绘制在菜单栏之上。

## 在 Python 中

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `desktop` | `None` | 要列出其窗口的桌面。 |
| `labels` | `False` | 每个标签块在编号之后是否带有窗口的 `short_name()`。 |
| `align` | `"left"` | 标签块靠向其宽度的哪一端：`"left"` 或 `"right"`。 |

宽度放不下的名字会被均匀截短，最多截到只剩编号；仍然放不下的部分在末尾计数显示，如 `+3`。标签块的工具提示是其窗口的完整名称，以及把它提到前面的按键。

它供样式表使用的部件：`WindowStrip::chip` 和 `WindowStrip::number`，每个都有用于最上面窗口的 `:selected`。

## 事件和按键

它不接受任何按键。单击一个标签块会激活那个窗口；在窗口条上滚动滚轮会把下一个或上一个编号的窗口提到前面，从最后一个循环回第一个。

## 另请参阅

- [库参考中的 `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md)、[Window](window.md)、[WindowList](window-list.md)
- [窗口和菜单](../10-windows-and-menus.md)
