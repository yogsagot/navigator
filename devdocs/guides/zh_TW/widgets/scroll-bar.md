<!-- source: ced21dbcbf18 -->
# ScrollBar

兩端各有一個箭頭、並以捲動方塊顯示檢視畫面在比自身更長的內容中位於何處的長條：即 Turbo Vision 的 `TScrollBar`。它是給滑鼠用的，從不取得鍵盤；按鍵歸旁邊的檢視畫面處理。[ListViewer](list-viewer.md) 已經內建一個；本頁是給您自己的檢視畫面用的。

![對話方塊中的一個垂直捲軸和一個水平捲軸](../../en/widgets/shots/scroll-bar.svg)

## 在標記中

**捲軸會發出事件，而不是自己移動。** 點按、拖曳或滾輪會引發一個帶有所要求值的 `ScrollEvent`；由擁有者決定，並透過設定 `value` 移動捲軸（以及它的檢視畫面）：

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

繫結的 `value`（`value: parent.top`）是常見的寫法：此時處理常式改為移動它所繫結的對象。

## 在 Python 中

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` 從程式碼提出同樣的要求：它發出事件，但不移動任何東西。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` 或 `horizontal`。 |
| `value` | `0` | 檢視畫面的起點，從 0 到 `maximum`。 |
| `maximum` | `0` | 最大的 `value`。零表示沒有東西可捲動：整條軌道、沒有捲動方塊。 |
| `page` | `1` | 點按軌道移動多遠，以及捲動方塊畫多長。 |
| `step` | `1` | 點按箭頭移動多遠。 |

| 樣式屬性 | 預設值 | 說明 |
|---|---|---|
| `chars` | 終端機的 | 箭頭、軌道與捲動方塊用哪些字元繪製。 |

它的部件是 `arrow` 與 `thumb`，供樣式表以不同於軌道的色彩著色。

## 事件與滑鼠

| 事件 | 攜帶的資料 | 時機 |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`：使用者要求前往的位置 | 點按、拖曳捲動方塊、滾輪 |

- 在箭頭上按下會以 `step` 移動，在軌道上按下會以 `page` 移動，而且只要在按下的部分上按住就會重複。
- 在捲動方塊上按下會拖曳它：捲軸會取得滑鼠，直到放開為止。
- 滾輪每一格移動三步。

## 另請參閱

- [程式庫參考中的 `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [事件、命令與按鍵](../05-events-commands-keys.md)
