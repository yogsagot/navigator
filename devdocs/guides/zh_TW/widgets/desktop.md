<!-- source: 1c0cf3dcafd1 -->
# Desktop

視窗所在的那一層：Turbo Vision 的 `TDeskTop`，但沒有它的背景。它保存視窗的順序（最上層的視窗擁有鍵盤），把視窗編號為 1 到 9，並執行視窗命令：放大、下一個、關閉、並排、層疊、清單。桌面本身不繪製任何東西，因此視窗之間會露出它背後的內容；這裡露出的是 DOS Navigator 的桌面圖樣。

![桌面上兩個重疊的視窗，第二個在最上層且為作用中](../../en/widgets/shots/desktop.svg)

## 在標記中

宣告為桌面子項的視窗從一開始就在桌面上，依序編號；最後一個在最上層。它們的矩形是使用者會改變的狀態，因此用 `=` 給定，永遠不用繫結。

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

把桌面放在視窗可以去的地方，通常填滿選單列與按鍵列之間的那一帶；它的大小由放置它的一方繫結，桌面縮小時，每個視窗都會被拉回到桌面上。

## 在 Python 中

`open()` 在最上層加入一個視窗，為它編號並把鍵盤交給它：

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

接著，在應用程式執行時：

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## 屬性與方法

| 名稱 | 說明 |
|---|---|
| `active_window` | 最上層、擁有鍵盤的視窗；桌面為空時為 `None`。反應式。 |
| `open_windows` | 依開啟順序排列的視窗，一個在視窗開啟或關閉時被替換的 tuple。反應式：繫結到它即可列出視窗。 |
| `open(window)` | 把視窗放到最上層，為它編號並把鍵盤交給它。 |
| `activate(window)` | 提升一個視窗，並把鍵盤還給上次擁有它鍵盤的控制項。 |
| `close_window(window)` | 移除一個視窗；下一個視窗成為作用中，編號隨之補齊。 |
| `windows()` | 由下到上的各個視窗。 |
| `window_numbered(n)` | 編號為 *n* 的視窗（如果有）。 |
| `next_window()`, `previous_window()` | 使下一個或上一個視窗成為作用中。 |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator 的 *視窗 > 並排*、*層疊* 與 *全部關閉*。 |

## 事件與按鍵

| 事件 | 時機 |
|---|---|
| `OpenedEvent` | 應用程式執行時開啟了一個視窗。 |
| `EmptiedEvent` | 最後一個視窗已關閉。 |

| 按鍵 | 作用 |
|---|---|
| Ctrl+F5 | 調整作用中視窗的大小或移動它 |
| Alt+Z | 放大作用中視窗 |
| F9, Shift+F9 | 下一個或上一個視窗 |
| Ctrl+F4 | 關閉作用中視窗 |
| Alt+0, Win+0 | 視窗清單 |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | 該編號的視窗 |

按鍵會在作用中視窗自己的子項之後才到達桌面，因此視窗可以把某個按鍵留給自己。

## 另請參閱

- [程式庫參考中的 `Desktop`](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md)、[WindowList](window-list.md)、[WindowStrip](window-strip.md)、[WindowManagerDialog](window-manager-dialog.md)
- [視窗與選單](../10-windows-and-menus.md)
