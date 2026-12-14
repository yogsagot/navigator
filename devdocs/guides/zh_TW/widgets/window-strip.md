<!-- source: f217fd9d443a -->
# WindowStrip

把 [Desktop](desktop.md) 的視窗依編號列在一行上，並標出最上層的那一個；點按其中一個會把它帶到前面，滾輪則逐一切換。Navigator 把它放在選單列的右端。視窗少於兩個時它不繪製任何東西，因為只有一個視窗時它永遠不會被遮住。

![右端帶有視窗列的選單列，下方有三個視窗](../../en/widgets/shots/window-strip.svg)

## 在標記中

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

視窗列放在選單列之後，所以會畫在選單列上面。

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

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `desktop` | `None` | 列出其視窗的桌面。 |
| `labels` | `False` | 標籤是否在編號之後帶有視窗的 `short_name()`。 |
| `align` | `"left"` | 標籤靠向寬度的哪一端：`"left"` 或 `"right"`。 |

名稱太長放不下時會平均截短，最多截到只剩編號；仍然放不下的部分會在最後計數為 `+3`。標籤的工具提示是其視窗的完整名稱，以及把它帶到前面的按鍵。

它供樣式表使用的部件：`WindowStrip::chip` 和 `WindowStrip::number`，兩者都有用於最上層視窗的 `:selected`。

## 事件與按鍵

它不接受任何按鍵。點按標籤會使該視窗成為作用中；在視窗列上捲動滾輪會把下一個或上一個編號的視窗帶到前面，從最後一個循環回到第一個。

## 另請參閱

- [程式庫參考中的 `WindowStrip`](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md)、[Window](window.md)、[WindowList](window-list.md)
- [視窗與選單](../10-windows-and-menus.md)
