<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

数字位置固定的输入行：日期、时间、文件权限模式。分隔符是这一行的一部分，不能被覆盖输入；只能输入数字，而且只能输入到数字的位置上。它底层是一个 [InputLine](input-line.md)，所以可以放在任何能放输入行的地方。

![对话框中的两个掩码输入行：一个日期和一个八进制的文件权限模式](../../en/widgets/shots/masked-line.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` 是格式：`9` 是一个数字的位置，`A` 是 12 小时制时间中 `am`/`pm` 的 `a` 或 `p` 的位置，其他任何字符都原样绘制并被跳过。`mask_for("%d-%m-%Y")`（在同一模块中）从 `strftime` 格式推导出一个掩码。

## 在 Python 中

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` 是整个文本，包括分隔符。空行在输入第一个数字之前一直为空；之后空着的位置是一个空格，所以把 `value` 当作日期读取之前要先检查它。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `mask` | `""` | 格式：`9` 为数字位置，`A` 为 `am`/`pm` 位置，其他均为字面字符。 |
| `base` | `10` | 一个位置接受哪些数字，`0` 到 `base - 1`；文件权限模式用八。 |
| `page_keys` | `True` | PgUp 和 PgDn 是否把该位置按十步进；关闭时，它们向外传递。 |
| `value` | `""` | 文本，同 [InputLine](input-line.md) 的。 |

## 按键

| 按键 | 作用 |
|---|---|
| 一个数字 | 覆盖插入符下的位置；插入符移到下一个位置 |
| `a`, `p` | 设置 `am`/`pm` 位置，无论插入符在哪里 |
| Left, Right, Home, End | 在各位置之间移动 |
| Up, Down | 把插入符下的数按该位置的位值步进，带进位并循环 |
| PgUp, PgDn | 按其十倍步进 |
| Delete, Backspace | 清空插入符下的位置；Backspace 随后后退一格 |
| Alt+Down | 在 [DateField](date-field.md) 或 [TimeField](time-field.md) 中下拉其按钮的选择器 |

其他所有按键都会被拒绝，包括字母和粘贴，对话框自己的按键除外。

## 另请参阅

- [库参考中的 `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md)、[DateField](date-field.md)、[TimeField](time-field.md)、[InputLine](input-line.md)
- [对话框和控件](../09-dialogs-and-controls.md)
