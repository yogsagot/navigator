<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md) 上一個有框線的視窗，使用者可以拖曳、調整大小、放大和關閉它：Turbo Vision 的 `TWindow`。視窗會互相重疊；最上面的那個是作用中視窗，擁有鍵盤。

![一個標題為 "Bookmarks" 的視窗，其中有一份清單](../../en/widgets/shots/window.svg)

## 在標記中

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

矩形是狀態：拖曳、調整大小和放大都會指派 `x`、`y`、`width` 和 `height`，所以請以 `=` 給它們起始值，而絕不要用繫結。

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

視窗要在桌面上開啟才會顯示，桌面會為它編號、把它放到最上面，並把鍵盤交給它：

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `title` | `""` | 置中顯示在上緣。 |
| `number` | `0` | 它在 Win+1 .. Win+9 和視窗列中的位置；由桌面指定。 |
| `closable` | `True` | 是否繪製 `[■]` 圖示，並以它關閉視窗。 |
| `zoomable` | `True` | 是否繪製 `[↑]` 圖示，以及按兩下標題是否放大。 |
| `resizable` | `True` | 右下角是否為調整大小的控點。 |
| `tileable` | `True` | *視窗 > 並排* 和 *層疊* 是否會排列它。 |
| `min_width`, `min_height` | `16`, `6` | 調整大小時所能縮到的最小尺寸。 |
| `zoomed` | `False` | 填滿整個桌面；由 `toggle_zoom()` 切換，絕不繫結。 |
| `first_focus` | `None` | 每當它成為作用中視窗時，鍵盤所到達的控制項。 |
| `local_menu` | `None` | 在它上面按右鍵或按 Shift+F10 時開啟的選單；請參閱 [ContextMenu](context-menu.md)。 |
| `help_topic` | `""` | 它是作用中視窗時 F1 所顯示的內容。 |

有東西可能遺失的視窗會從 `must_ask()` 傳回 `True`，並在 `ask_to_close()` 中詢問；關閉圖示、Ctrl+F4、*全部關閉* 和結束程式都會經過它們。

## 按鍵

桌面的按鍵作用於作用中視窗：

| 按鍵 | 作用 |
|---|---|
| Ctrl+F5 | 調整大小與移動：方向鍵移動，Shift+方向鍵調整大小，Enter 保留，Esc 復原 |
| Alt+Z | 放大，或還原 |
| F9, Shift+F9 | 下一個或上一個視窗 |
| Ctrl+F4 | 關閉 |
| Alt+0 | 視窗清單（[WindowManagerDialog](window-manager-dialog.md)） |
| Alt+Shift+F1 .. F9 | 該編號的視窗 |

拖曳標題會移動它，拖曳控點會調整大小，點按 `[■]` 會關閉它。

## 另請參閱

- [程式庫參考中的 `Window`](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md)、[WindowStrip](window-strip.md)、[WindowManagerDialog](window-manager-dialog.md)
- [視窗與選單](../10-windows-and-menus.md)
