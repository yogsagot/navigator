<!-- source: 4d80a046ef86 -->
# WindowList

一个以窗口为行的列表：DOS Navigator 的 `TWindowList`，即[窗口管理器](window-manager-dialog.md)中的列表。每行是窗口的编号及其 `list_name()`；光标就停在要操作的窗口上，因此不必维护一个同步的平行列表。

![对话框中的三个窗口组成的列表，每个都带编号](../../en/widgets/shots/window-list.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

列表从 Python 中填充：`dialog.windows.show(desktop.windows())`。

## 在 Python 中

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` 列出它们，并向每个新窗口询问一次 `list_name()`；名称为空的窗口不列出。`selected` 是光标下的窗口。

## 属性

`WindowList` 是一个 [ListViewer](list-viewer.md)；它的 `items` 就是各个窗口。

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 列出的窗口；通过 `show()` 设置。 |
| `cursor` | `0` | 光标所在的行。 |
| `selected` | | 光标下的窗口，或 None。 |

## 事件和按键

| 按键 | 作用 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 移动光标 |
| Enter、双击 | 发出 `ChosenEvent`，其 `node` 为该窗口 |
| 1 .. 9 | 直接选择该编号的窗口 |

## 另请参阅

- [库参考中的 `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)、[ListViewer](list-viewer.md)、[Window](window.md)
- [窗口和菜单](../10-windows-and-menus.md)
