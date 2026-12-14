<!-- source: 9a294b3f4fbf -->
# DateField

一个标题、一个存放日期的行，以及一个展开日历以从中选取日期的 `▐↓▌` 按钮：即一个 [Field](field.md)，其历史按钮是一个 [DateButton](date-button.md)。这一行是一个 [MaskedLine](masked-line.md)，数字位于 `date_format` 指定的位置。

![对话框中一个存有 15-03-2026 的日期字段](../../en/widgets/shots/date-field.svg)

## 在标记中

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

与 [Field](field.md) 不同，`DateField` 没有自己的高度：要写 `height: 1`。`value` 是这一行的文本，按 `date_format` 的写法表示。从 Python 中为它赋初值（`dialog.due.value = "15-03-2026"`），并以同样的方式读回；`datetime.datetime.strptime(value, format)` 把它转换为日期。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `label_text` | `""` | 标题，含一个 `~A~` 片段。 |
| `label_width` | `12` | 输入行开始之前标题占用的列数。 |
| `date_format` | `"%d-%m-%Y"` | 这一行如何书写日期，用 `strftime` 的指令表示。 |
| `value` | `""` | 行中的文本（其 `MaskedLine` 的 `value` 的别名）。 |

它的子控件有 id：`caption`（[Label](label.md)）、`entry`（[MaskedLine](masked-line.md)）和 `picker`（[DateButton](date-button.md)）。

## 按键

| 按键 | 作用 |
|---|---|
| 数字 | 覆盖输入到格式指定的位置 |
| Up, Down | 按插入符所在的位置调整日期：一天或十天、一个月或十个月、一年直至一千年 |
| Alt+Down | 展开日历 |
| Alt+字母 | 标题中标出的字母让这一行获得焦点 |

调整会像日历一样进位：`31-10-2026` 加一天是 `01-11-2026`。

## 另请参阅

- [库参考中的 `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md)、[TimeField](time-field.md)、[MaskedField](masked-field.md)、[Field](field.md)
- [对话框和控件](../09-dialogs-and-controls.md)
