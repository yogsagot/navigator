<!-- source: ff1567019586 -->
# ChoiceLine

一个只能选择、不能键入的输入行：它的文本只能来自一个固定列表，由旁边的 `▐↓▌` 按钮下拉出来。它的外观和获取焦点的方式与 [InputLine](input-line.md) 相同，因此不会出现输入错误。大多数对话框通过 [ChoiceField](choice-field.md) 使用它，后者加上了标题和按钮。

![一个内容为 "root" 的选择行及其下拉按钮](../../en/widgets/shots/choice-line.svg)

## 在标记中

列表属于按钮：一个给定了 `choices` 并与该行关联的 `History`：

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## 在 Python 中

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` 从代码中下拉列表；`owner.value` 就是所选的值。

## 属性

`ChoiceLine` 没有在 [InputLine](input-line.md) 的属性之外增加任何属性：`value` 是文本，即按钮的 `choices` 之一，或者它的初始值。列表就是关联的 `History` 的 `choices`。

## 按键

| 按键 | 作用 |
|---|---|
| 除下面这些以外的任何键，包括 Enter | 下拉列表；可打印的键还会开始在列表中搜索，所以输入 `ro` 会落到 `root` 上 |
| Tab, Shift+Tab, Esc, Alt+字母 | 留给对话框处理 |
| Up, Down | 留给对话框处理 |

单击也会下拉列表；粘贴会被拒绝。在下拉的列表中，Enter 或双击选取该条目，Esc 则让输入行保持原样。

## 另请参阅

- [库参考中的 `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md)、[HistoryList](history-list.md)、[DropDown](drop-down.md)
- [对话框和控件](../09-dialogs-and-controls.md)
