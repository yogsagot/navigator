<!-- source: 2238d4e7a151 -->
# TimeField

一个标题、一个存放时间的输入行，以及一个 `▐↓▌` 按钮，按下它会下拉一个钟面以便从中挑选时间：一个历史按钮为 [TimeButton](time-button.md) 的 [Field](field.md)。输入行是一个 [MaskedLine](masked-line.md)，数字位于 `time_format` 指定的位置。

![对话框中的时间字段，值为 09:30:00](../../en/widgets/shots/time-field.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

和 [DateField](date-field.md) 一样，`TimeField` 没有自己的高度：要写 `height: 1`。`value` 是输入行的文本，按 `time_format` 的写法书写；在字段构建完成后再设置它。

12 小时制格式（`%I:%M %p`）以 `am`/`pm` 读写；不含 `%S` 的格式在钟面上也不显示秒。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `label_text` | `""` | 标题，带一个 `~A~` 段。 |
| `label_width` | `12` | 输入行开始之前标题占据的列数。 |
| `time_format` | `"%H:%M:%S"` | 输入行如何书写时间，使用 `strftime` 的指令。 |
| `value` | `""` | 输入行中的文本（其 `MaskedLine` 的 `value` 的别名）。 |

它的子控件都有 id：`caption`（[Label](label.md)）、`entry`（[MaskedLine](masked-line.md)）和 `picker`（[TimeButton](time-button.md)）。

## 按键

| 按键 | 作用 |
|---|---|
| 数字 | 覆盖输入到格式指定的位置上 |
| Up, Down | 按插入符所在的位调整时间，在一天之内循环回绕 |
| Alt+Down | 下拉钟面 |
| Alt+字母 | 标题中标出的字母让输入行获得焦点 |

调整时像时钟一样进位：`23:59:30` 加一分钟是 `00:00:30`。

## 另请参阅

- [库参考中的 `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md)、[DateField](date-field.md)、[MaskedField](masked-field.md)、[Field](field.md)
- [对话框和控件](../09-dialogs-and-controls.md)
