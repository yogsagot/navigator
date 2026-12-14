<!-- source: 78e589ee2582 -->
# ProgressBar

隨著工作完成而填滿的進度列：`value` 對 `total`，以 DOS Navigator 的量表字元繪製，`█` 表示已完成的部分，`▒` 表示其餘部分。它的長度由放置它的一方決定；旁邊的百分比或計數由您自己寫。

![正在複製檔案的對話方塊，進度列填滿五分之二，下方顯示 40%](../../en/widgets/shots/progress-bar.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

把 `value` 和 `total` 繫結到計算工作量的東西；只要其中一個改變，進度列就會重繪。

## 在 Python 中

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

在執行緒上進行的工作把進度回報到一般欄位中；請在事件迴圈上（用計時器或投遞的事件）把它們複製到 `value`，絕不要從執行緒本身複製。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `value` | `0` | 工作已進行到哪裡。 |
| `total` | `0` | 工作總共有多少。`0` 或更小表示工作中沒有內容，顯示為已完成。 |
| `fraction` | 計算值 | 已完成的比例，從 0 到 1。 |
| `percent` | 計算值 | 整數百分比，無條件捨去：只有完成時才是 100。 |

| 樣式屬性 | 預設值 | 說明 |
|---|---|---|
| `chars` | `dos` | 使用的字元：`dos`（`█▒`）或 `ascii`（`#.`）。 |
| `::done` 部件 | 控制項的樣式 | 已完成的部分，供樣式表把它與其餘部分分開上色。 |

它的高度預設為一列。如果它沒有自己的 `tooltip`，滑鼠停在它上面時會顯示確切完成了多少、總共多少，以及還剩多少。

## 另請參閱

- [程式庫參考中的 `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md)，用於無法得知何時結束的工作
- [事件迴圈](../02-event-loop.md)，說明如何從執行緒回報
