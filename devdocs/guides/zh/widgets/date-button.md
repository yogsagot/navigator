<!-- source: 2d50aa797923 -->
# DateButton

日期输入行旁边的 `▐↓▌`，以及它下拉的 `Calendar`：带有可用于选择的光标的 Turbo Vision `TCalendarView`。按钮按 `date_format` 读取它的输入行，在那一天（或今天）打开，并以同样的写法把选中的日期写回。[DateField](date-field.md) 就是把标题、输入行和这个按钮合在一起。

![一个日期输入行，其日历已下拉，显示 2026 年 3 月](../../en/widgets/shots/date-button.svg)

## 在标记中

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` 指定按钮读取和填写的输入行。在输入行中按 Alt+Down 会下拉日历，与点击按钮效果相同。

## 在 Python 中

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` 从代码中下拉日历；它返回 `Calendar`，当输入行无法接受日期时返回 `None`。

## Calendar

日历显示一个月：顶行两个箭头之间是月份和年份，然后是星期名称、六周，下面是按 `date_format` 写出的光标所在日期——也就是选择时将写入的内容。每周从星期一开始（`first_weekday`，或对所有日历生效的 `CalendarView.default_first_weekday`）。点击月份或年份会下拉它们的列表。`CalendarView` 是不带边框的同一网格，用于单独的窗口。

| `CalendarView` 属性 | 默认值 | 说明 |
|---|---|---|
| `day` | `2000-01-01` | 光标所在的日期；显示的月份就是它所在的月份。 |
| `first_weekday` | `0` | 第一列是星期几：0 是星期一，6 是星期日。 |
| `date_format` | `""` | 各周下方那一行如何写出日期；为空时没有这一行。 |
| `system` | `"gregorian"` | 网格所用的历法，`navml.calendars.SYSTEMS` 中的一个键。 |
| `label` | `""` | 各周下方那一行用哪种历法写出日期。 |
| `compact` | `False` | 只显示该月实有的周，写出日期的那一行紧接在它们下方。 |

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `link` | `None` | 按钮读取和填写的输入行。 |
| `date_format` | `"%d-%m-%Y"` | 输入行如何写出日期，使用 `strftime` 的指令。 |

## 按键

在输入行中：

| 按键 | 作用 |
|---|---|
| Alt+Down | 下拉日历 |
| Up, Down | 按插入符所在的位置增减日期 |

在日历中：

| 按键 | 作用 |
|---|---|
| Left, Right, Up, Down | 一天、一周 |
| PgUp, PgDn | 一个月 |
| Ctrl+PgUp, Ctrl+PgDn | 一年 |
| Home, End | 本月的第一天和最后一天 |
| T | 今天 |
| M, Y | 下拉月份或年份的列表 |
| Tab, Shift+Tab | 在日期、月份和年份之间切换 |
| Enter, Space | 选择该日期：它进入输入行 |
| Esc | 关闭，输入行保持原样 |

点击某一天即选中它；点击箭头或滚动滚轮会翻月。

## 另请参阅

- [库参考中的 `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)、[TimeButton](time-button.md)、[MaskedLine](masked-line.md)、[HistoryList](history-list.md)
- [对话框和控件](../09-dialogs-and-controls.md)
