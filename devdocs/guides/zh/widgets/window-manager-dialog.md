<!-- source: 52603f794f43 -->
# WindowManagerDialog

窗口 > 列表（Alt+0）：DOS Navigator 的 *窗口管理器*。它在一个 [WindowList](window-list.md) 中列出 [Desktop](desktop.md) 的窗口，最上层的在前；OK 以光标下的窗口作答，Close 关闭该窗口，只要还有窗口剩下，对话框就保持打开。

![窗口管理器列出三个窗口](../../en/widgets/shots/window-manager-dialog.svg)

桌面会为 `WindowManager` 命令（Alt+0、Win+0）自己打开它，并把选中的窗口调到前面，所以应用程序通常只需要这个按键，别的什么都不用做。

## 在标记中

从它派生的文档可以修改它显示的文字，或者它的 Help 按钮请求哪个帮助页面；在手写的一半中，列表是 `windows`，按钮是 `pick`、`shut`、`abandon` 和 `helper`：

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## 在 Python 中

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

像任何对话框一样，在处理函数启动的任务中运行它，绝不在处理函数内部 await：

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## 属性

| 名称 | 说明 |
|---|---|
| `desktop` | 列出其窗口的桌面；构造函数的参数。 |
| `windows` | [WindowList](window-list.md)。 |
| `refresh()` | 重新列出桌面上可见的窗口，最上层的在前。 |
| `accept()` | 光标下的窗口：对话框的答案。 |
| `close_selected()` | 关闭光标下的窗口，必要时先询问。 |

它是一个 70 乘 14 的 [Dialog](dialog.md)，每个矩形都与原版相同。光标下的窗口不是 `closable` 时，Close 显示为灰色；最后一个窗口关闭时，对话框也随之关闭。

## 按键

| 按键 | 作用 |
|---|---|
| Enter, Alt+K | 以光标下的窗口作答 |
| Alt+L | 关闭该窗口 |
| 1 .. 9 | 以该编号的窗口作答 |
| Esc | 取消 |
| Alt+H | 帮助：应用程序的 `Help` 命令 |

## 另请参阅

- [库参考中的 `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md)、[Window](window.md)、[Desktop](desktop.md)、[Dialog](dialog.md)
- [窗口和菜单](../10-windows-and-menus.md)
