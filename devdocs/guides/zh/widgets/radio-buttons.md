<!-- source: 6d035ea79436 -->
# RadioButtons

一列选项，其中恰好选中一个：Turbo Vision 的 `TRadioButtons`。它的 `value` 是所选选项的索引。它是一个 [Cluster](cluster.md)，[CheckBoxes](check-boxes.md) 也是。

![对话框中的三个单选按钮，选中了第二个](../../en/widgets/shots/radio-buttons.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## 在 Python 中

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

答案可以按索引读取，也可以按标题读取：

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `items` | `[]` | 各个标题，每个可带一个 `~A~` 字母。 |
| `value` | `0` | 所选选项的索引。 |
| `sel` | `0` | 键盘所在的选项；在这里移动它也会选中该选项。 |
| `enable_mask` | `-1` | 可以选择的选项，每项一位；清零的位使该选项显示为灰色。 |
| `tooltips` | `[]` | 每个选项的工具提示，与 `items` 一一对应。 |
| `choice` | | 所选的标题，不带 `~` 标记（只读）。 |

超出 `height` 的行会接着排到另一列。

## 按键

| 按键 | 作用 |
|---|---|
| Up, Down, Home, End | 移动，并选中移动到的选项 |
| Left, Right | 有多列时，切换到另一列 |
| Space | 选中该选项 |
| Alt+字母，字母 | 选中标题标出该字母的选项 |

单击选中指针下的选项。

## 另请参阅

- [库参考中的 `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md)、[ChoiceField](choice-field.md)、[Cluster](cluster.md)
- [对话框和控件](../09-dialogs-and-controls.md)
