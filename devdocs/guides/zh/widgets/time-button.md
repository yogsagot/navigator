<!-- source: 5f9aca1879be -->
# TimeButton

时间输入行旁边的 `▐↓▌`，以及它下拉的 `TimePicker`：一个小钟面，时、分、秒并排，每个的上方和下方各有一个箭头。按钮按 `time_format` 读取它的输入行，在那个时间（或现在）打开，并以同样的写法把选中的时间写回。[TimeField](time-field.md) 就是把标题、输入行和这个按钮合在一起。

![一个时间输入行，其选择器已下拉，停在 09:30:00](../../en/widgets/shots/time-button.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` 指定按钮读取和填写的输入行。在输入行中按 Alt+Down 会下拉选择器，与点击按钮效果相同。

## 在 Python 中

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` 从代码中下拉选择器；它返回 `TimePicker`，当输入行无法接受时间时返回 `None`。

## TimePicker

| `TimePicker` 属性 | 默认值 | 说明 |
|---|---|---|
| `values` | `(0, 0, 0)` | 时、分、秒，总是 24 小时制。 |
| `column` | `0` | 按键增减其中哪一个：0、1 或 2。 |
| `seconds` | `True` | 是否显示并增减秒。 |
| `twelve` | `False` | 小时是否以 1 到 12 显示，最后有一个 `am`/`pm` 列。 |

按钮根据其格式设置 `seconds` 和 `twelve`：`%S` 显示秒，`%p` 显示 `am`/`pm` 列。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `link` | `None` | 按钮读取和填写的输入行。 |
| `time_format` | `"%H:%M:%S"` | 输入行如何写出时间，使用 `strftime` 的指令。 |

## 按键

在输入行中：

| 按键 | 作用 |
|---|---|
| Alt+Down | 下拉选择器 |
| Up, Down | 按插入符所在的位置增减时间 |

在选择器中：

| 按键 | 作用 |
|---|---|
| Left, Right, Tab, Shift+Tab | 选择时、分或秒 |
| Up, Down | 把选中的那一项增减一，到头后回绕 |
| PgUp, PgDn | 增减十 |
| 两位数字 | 设置它，并转到下一项 |
| N | 现在 |
| A, P | 上午或下午，在 12 小时制钟面上 |
| Enter | 选择：时间进入输入行 |
| Esc | 关闭，输入行保持原样 |

点击某个数字即选中它，点击 `▲` 或 `▼` 会增减它，在某个数字上滚动滚轮会增减那一项。

## 另请参阅

- [库参考中的 `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)、[DateButton](date-button.md)、[MaskedLine](masked-line.md)
- [对话框和控件](../09-dialogs-and-controls.md)
