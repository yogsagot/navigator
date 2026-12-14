<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) 上一个带边框的窗口，用户可以拖动、调整大小、缩放和关闭它：Turbo Vision 的 `TWindow`。窗口可以相互重叠；最上面的一个是活动窗口，持有键盘。

![一个标题为 "Bookmarks" 的窗口，内有一个列表](../../en/widgets/shots/window.svg)

## 在标记中

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

矩形是状态：拖动、调整大小和缩放会给 `x`、`y`、`width` 和 `height` 赋值，所以要用 `=` 给它们初始值，永远不要用绑定。

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

窗口通过在桌面上打开来显示，桌面会给它编号，把它放到最上面并交给它键盘：

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `title` | `""` | 在上边缘居中显示。 |
| `number` | `0` | 它在 Win+1 .. Win+9 和窗口条中的位置；由桌面给出。 |
| `closable` | `True` | 是否绘制 `[■]` 图标并用它关闭窗口。 |
| `zoomable` | `True` | 是否绘制 `[↑]` 图标，以及双击标题是否缩放。 |
| `resizable` | `True` | 右下角是否是调整大小的手柄。 |
| `tileable` | `True` | *窗口 > 平铺* 和 *层叠* 是否排列它。 |
| `min_width`, `min_height` | `16`, `6` | 调整大小所能达到的最小尺寸。 |
| `zoomed` | `False` | 是否填满整个桌面；由 `toggle_zoom()` 切换，永远不要绑定。 |
| `first_focus` | `None` | 窗口每次成为活动窗口时键盘进入的控件。 |
| `local_menu` | `None` | 在窗口上右键单击或按 Shift+F10 时打开的菜单；参见 [ContextMenu](context-menu.md)。 |
| `help_topic` | `""` | 窗口活动时 F1 显示的内容。 |

有内容可能丢失的窗口从 `must_ask()` 返回 `True`，并在 `ask_to_close()` 中询问；关闭图标、Ctrl+F4、*全部关闭* 和退出都会经过它们。

## 按键

桌面的按键作用于活动窗口：

| 按键 | 作用 |
|---|---|
| Ctrl+F5 | 移动和调整大小：方向键移动，Shift+方向键调整大小，Enter 保留，Esc 还原 |
| Alt+Z | 缩放，或恢复原状 |
| F9, Shift+F9 | 下一个或上一个窗口 |
| Ctrl+F4 | 关闭 |
| Alt+0 | 窗口列表（[WindowManagerDialog](window-manager-dialog.md)） |
| Alt+Shift+F1 .. F9 | 该编号的窗口 |

拖动标题移动窗口，拖动手柄调整大小，点击 `[■]` 关闭窗口。

## 另请参阅

- [库参考中的 `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)、[WindowStrip](window-strip.md)、[WindowManagerDialog](window-manager-dialog.md)
- [窗口和菜单](../10-windows-and-menus.md)
