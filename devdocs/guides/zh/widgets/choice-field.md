<!-- source: 5cc31465d886 -->
# ChoiceField

一行之内的一个标题、一个 [ChoiceLine](choice-line.md) 和下拉其选项的 `▐↓▌` 按钮：一个值只能取固定列表之一的 [Field](field.md)。纯标记实现，由三个控件组成的 `HorizontalLayout`。

![对话框中的两个选择字段，所有者为 "root"，组为 "staff"](../../en/widgets/shots/choice-field.svg)

## 在标记中

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` 和 `choices` 是输入行和按钮对应属性的别名，因此调用方从不需要深入内部：`dialog.owner.value`。别名要等字段建好子控件后才连到目标，所以应在构造之后设置它们，而不是作为构造函数的关键字参数。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `label_text` | `""` | 标题，其中一个 `~A~` 字母把焦点交给输入行。 |
| `label_width` | `12` | 标题在输入行之前所占的列数。 |
| `value` | `""` | 输入行中的文本：`choices` 之一，或初始设置的值。 |
| `choices` | `[]` | 按钮下拉显示的内容。 |
| `key` | `""` | 它所编辑的项的名称，供一个统一填充和收集字段的页面使用。 |

它高一行；不要在它下面写 `height: 1`。子控件是 `caption`、`entry` 和 `history`。

## 按键

与 [ChoiceLine](choice-line.md) 相同：除 Tab、Shift+Tab、Esc、Up、Down 和 Alt+字母外，任何按键都会下拉列表，可打印字符则在列表中搜索。Alt 加标题的字母把键盘交给输入行。

## 另请参阅

- [库参考中的 `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)、[Field](field.md)、[DropDown](drop-down.md)
- [对话框和控件](../09-dialogs-and-controls.md)
