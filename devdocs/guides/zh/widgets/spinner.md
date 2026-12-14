<!-- source: b45439e2b546 -->
# Spinner

工作进行时不停转动的一个单元格：用于无法预知何时结束的工作，免得一个写着 *Reading file* 的框看起来像程序挂起了。只要它在屏幕上，就每隔 `interval` 毫秒自动前进一帧。

![一个正在读取文件的框，消息旁边有一个转动的旋转指示器](../../en/widgets/shots/spinner.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## 在 Python 中

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

挂载时开始转动，移除时停止：无需手动启动或停止。把 `interval` 设为 `0` 让它静止，或者在工作完成后隐藏它（`visible`）。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `interval` | `100` | 两帧之间的毫秒数；`0` 或更小则静止。 |
| `frame` | `0` | 正在显示的帧；它一直递增，单元格显示它对字符集长度取模的结果。 |

| 样式属性 | 默认值 | 说明 |
|---|---|---|
| `frames` | `auto` | 它轮流显示的字符：`auto` 和 `dos`（`▌▀▐▄`）、`braille`（`⠋⠙⠹…`）或 `ascii`。 |

它自己的值在构造之后赋值（`spinner.interval = 0`），不作为关键字参数传入。

## 另请参阅

- [库参考中的 `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md)，用于已知长度的工作
- [Timer](timer.md)，它在同一个时钟上运行
