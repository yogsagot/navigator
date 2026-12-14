<!-- source: 2c764be8188a -->
# TabStrip

一列標籤頁，每份文件一個，各自帶有關閉標記：編輯器視窗在文字上方顯示的就是它。與 [TabView](tab-view.md) 不同，它不擁有任何頁面。它存放標題，並以事件告知滑鼠要求了什麼；由它所在的視窗切換、關閉與重新排列文件。

![一個視窗，有一列三個標籤頁，第二個標示為未儲存](../../en/widgets/shots/tab-strip.svg)

## 在標記中

`items` 是由 `TabItem` 組成的 tuple，從 Python 設定；標記負責擺放標籤頁列並處理它的事件。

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

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `()` | 各個標籤頁，由左到右，為 `TabItem`。要變更時請取代整個 tuple。 |
| `current` | `-1` | 目前標籤頁的索引；`-1` 表示沒有。 |
| `first` | `0` | 可見的第一個標籤頁，用於寬度容納不下的過長標籤頁列。 |

`TabItem` 包含 `caption`、`marked`（未儲存：名稱前會有一個 `☼`）與 `tooltip`。

部件：`::tab`（目前的標籤頁帶有 `:selected`）、`::close`、`::mark`、`::arrow`。

| 方法 | 作用 |
|---|---|
| `reveal(index)` | 捲動，讓標籤頁 *index* 可見 |
| `scroll(delta)` | 把標籤頁列移動 *delta* 個標籤頁 |
| `tab_at(x)` | 第 *x* 欄下方的標籤頁 |

## 事件

| 事件 | 時機 | 處理常式 |
|---|---|---|
| `TabSelected(index)` | 按下某個標籤頁 | `on_tab_selected` |
| `TabClosing(index)` | 點按它的 `×` | `on_tab_closing` |
| `TabMoved(old, new)` | 按住的標籤頁被拖曳超過相鄰標籤頁的一半 | `on_tab_moved` |

按右鍵會開啟一個含有 *關閉*、*全部關閉* 與 *關閉其他* 的選單，它們從標籤頁列往外要求 `CloseTab`、`CloseAllTabs` 與 `CloseOtherTabs` 命令（`navml.widgets.tab_strip.commands`）：由視窗處理。滾輪與箭頭可以捲動寬度容納不下的過長標籤頁列。

## 另請參閱

- [程式庫參考中的 `TabStrip`](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [事件、命令與按鍵](../05-events-commands-keys.md)
