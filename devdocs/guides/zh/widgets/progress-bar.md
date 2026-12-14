<!-- source: 78e589ee2582 -->
# ProgressBar

随着工作完成而填满的进度条：`value` 占 `total` 的比例，用 DOS Navigator 的进度条字符绘制，已完成部分用 `█`，其余部分用 `▒`。它的长度由放置它的一方决定；旁边的百分比或计数由你自己来写。

![一个正在复制文件的对话框，进度条填满五分之二，下面显示 40%](../../en/widgets/shots/progress-bar.svg)

## 在标记中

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

把 `value` 和 `total` 绑定到计量工作的值上；其中任何一个改变时，进度条都会重绘。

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

在线程上完成的工作把进度报告到普通字段中；在事件循环上（用定时器或投递的事件）把它们复制到 `value`，绝不要从线程本身复制。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `value` | `0` | 工作进行到了哪里。 |
| `total` | `0` | 工作一共有多少。`0` 或更小表示没有内容的工作，显示为已完成。 |
| `fraction` | 计算值 | 完成了多少，从 0 到 1。 |
| `percent` | 计算值 | 整数百分比，向下取整：只有完成时才是 100。 |

| 样式属性 | 默认值 | 说明 |
|---|---|---|
| `chars` | `dos` | 所用字符：`dos`（`█▒`）或 `ascii`（`#.`）。 |
| `::done` 部件 | 控件的样式 | 已完成的部分，供样式表与其余部分区分着色。 |

它的高度默认为一行。如果它没有自己的 `tooltip`，鼠标停留在它上面时会准确显示完成了多少、总共多少以及还剩多少。

## 另请参阅

- [库参考中的 `ProgressBar`](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md)，用于无法预知何时结束的工作
- [事件循环](../02-event-loop.md)，关于从线程报告进度
