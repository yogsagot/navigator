<!-- source: 4d80a046ef86 -->
# WindowList

每一列都是一個視窗的清單：DOS Navigator 的 `TWindowList`，也就是[視窗管理器](window-manager-dialog.md)中的那份清單。每一列是視窗的編號和它的 `list_name()`；游標位於要操作的視窗上，所以不需要另外維護一份同步的清單。

![對話方塊中三個視窗的清單，每個都帶有編號](../../en/widgets/shots/window-list.svg)

## 在標記中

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

清單從 Python 填入：`dialog.windows.show(desktop.windows())`。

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

`show(windows)` 列出它們，對每個新視窗只詢問一次它的 `list_name()`；名稱為空的視窗會被略過。`selected` 是游標下的視窗。

## 屬性

`WindowList` 是一個 [ListViewer](list-viewer.md)；它的 `items` 就是各個視窗。

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 所列出的視窗；透過 `show()` 設定。 |
| `cursor` | `0` | 游標所在的列。 |
| `selected` | | 游標下的視窗，或 None。 |

## 事件與按鍵

| 按鍵 | 作用 |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | 移動游標 |
| Enter、按兩下 | 發出 `ChosenEvent`，其 `node` 為該視窗 |
| 1 .. 9 | 直接選擇該編號的視窗 |

## 另請參閱

- [程式庫參考中的 `WindowList`](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md)、[ListViewer](list-viewer.md)、[Window](window.md)
- [視窗與選單](../10-windows-and-menus.md)
