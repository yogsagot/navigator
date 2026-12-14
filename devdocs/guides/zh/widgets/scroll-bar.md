<!-- source: ced21dbcbf18 -->
# ScrollBar

两端各有一个箭头、中间有一个滑块的滚动条，滑块显示视图在比它自身更长的内容中所处的位置：即 Turbo Vision 的 `TScrollBar`。它是供鼠标使用的部件，从不占有键盘；按键由它旁边的视图处理。[ListViewer](list-viewer.md) 已经自带一个；本页是为你自己的视图准备的。

![对话框中的一个垂直滚动条和一个水平滚动条](../../en/widgets/shots/scroll-bar.svg)

## 在标记中

**滚动条只发出事件，而不自己移动**。点击、拖动或滚轮会引发一个带有所请求值的 `ScrollEvent`；由所有者来决定，并通过设置 `value` 移动滚动条（及其视图）：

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

绑定的 `value`（`value: parent.top`）是常见的写法：处理函数改为移动它所绑定的对象。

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

`await bar.scroll_to(value)` 从代码中提出同样的请求：它发出事件，不移动任何东西。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` 或 `horizontal`。 |
| `value` | `0` | 视图的起始位置，从 0 到 `maximum`。 |
| `maximum` | `0` | 最大的 `value`。为零时：没有可滚动的内容，轨道完整，没有滑块。 |
| `page` | `1` | 点击轨道时移动的距离，以及滑块绘制的长度。 |
| `step` | `1` | 点击箭头时移动的距离。 |

| 样式属性 | 默认值 | 说明 |
|---|---|---|
| `chars` | 终端的 | 绘制箭头、轨道和滑块所用的字符。 |

它的部件是 `arrow` 和 `thumb`，供样式表为它们设置与轨道不同的颜色。

## 事件和鼠标

| 事件 | 携带 | 时机 |
|---|---|---|
| `ScrollEvent`（`on_scroll`） | `value`：用户要求去的位置 | 点击、拖动滑块、滚轮 |

- 在箭头上按下按 `step` 移动，在轨道上按下按 `page` 移动，按住在所按部件上方时两者都会重复。
- 在滑块上按下就会拖动它：滚动条占有鼠标，直到释放。
- 滚轮每格移动三步。

## 另请参阅

- [库参考中的 `ScrollBar`](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md)、[TreeView](tree-view.md)
- [事件、命令和按键](../05-events-commands-keys.md)
