<!-- source: 52603f794f43 -->
# WindowManagerDialog

*視窗 > 清單*（Alt+0）：DOS Navigator 的*視窗管理器*。它在一個 [WindowList](window-list.md) 中列出 [Desktop](desktop.md) 的視窗，最上層的在前；OK 以游標下的視窗作答，Close 關閉該視窗，並在還有視窗時保持開啟。

![視窗管理器列出三個視窗](../../en/widgets/shots/window-manager-dialog.svg)

桌面會為 `WindowManager` 命令（Alt+0、Win+0）自行開啟它，並把所選的視窗移到前面，所以應用程式通常除了按鍵之外什麼都不需要。

## 在標記中

文件衍生自它，以變更它顯示的文字或它的 Help 按鈕要求的說明頁面；在手寫的那一半中，清單是 `windows`，按鈕是 `pick`、`shut`、`abandon` 和 `helper`：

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

像任何對話方塊一樣，從處理常式啟動的任務中執行它，絕不在處理常式內 await：

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## 屬性

| 名稱 | 說明 |
|---|---|
| `desktop` | 要列出其視窗的桌面；建構函式的引數。 |
| `windows` | [WindowList](window-list.md)。 |
| `refresh()` | 重新列出桌面上可見的視窗，最上層的在前。 |
| `accept()` | 游標下的視窗：對話方塊的答案。 |
| `close_selected()` | 關閉游標下的視窗，必要時先詢問。 |

它是一個 70 乘 14 的 [Dialog](dialog.md)，每個矩形都與原版相同。游標下的視窗不是 `closable` 時，Close 會以灰色顯示；最後一個視窗關閉時，對話方塊也會關閉。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Enter、Alt+K | 以游標下的視窗作答 |
| Alt+L | 關閉該視窗 |
| 1 .. 9 | 以該編號的視窗作答 |
| Esc | 取消 |
| Alt+H | 說明：應用程式的 `Help` 命令 |

## 另請參閱

- [程式庫參考中的 `WindowManagerDialog`](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md)、[Window](window.md)、[Desktop](desktop.md)、[Dialog](dialog.md)
- [視窗與選單](../10-windows-and-menus.md)
