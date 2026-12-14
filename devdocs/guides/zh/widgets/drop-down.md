<!-- source: ea6e78e6edaf -->
# DropDown

按钮在对话框的输入行上弹出的下拉框：带边框、投下阴影、作为模态框叠放在对话框之上，按 Esc、做出选择或在它外面单击时收起。它不是你放置的控件，而是库中三个下拉框共用的基类——[HistoryList](history-list.md)（一个列表）、[DateButton](date-button.md) 的 `Calendar`（一个月历）和 [TimeButton](time-button.md) 的 `TimePicker`（一个钟面）——也是你自己的下拉框的基类。

![一个选择字段，其用户列表下拉在对话框之上](../../en/widgets/shots/drop-down.svg)

## 在标记中

下拉框从不声明：声明的是弹出它的按钮。这里 [ChoiceField](choice-field.md) 的 `▐↓▌` 弹出其 `choices` 的 `HistoryList`：

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## 在 Python 中

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` 从代码中弹出它，和按键或单击输入行的效果一样。

## 自己的下拉框

把 `DropDown` 混入到它所属的视图之后，用 `pin_rect` 按屏幕坐标放置，再交给应用程序的 `overlay`。`close()` 将其收起：

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `close_on_outside_click` | `True` | 在外面单击是否像 Esc 一样关闭它。 |
| `shadow` | `True` | 投下窗口的阴影（类属性）。 |

它从一开始就是模态的：键盘一直留在它里面，直到它关闭。

## 按键

| 按键 | 作用 |
|---|---|
| Esc | 关闭它，不做选择 |
| Enter，双击 | 选择（视图自己的 `choose()`） |

视图自己的按键优先：`HistoryList` 用方向键移动，并在输入时搜索。

## 另请参阅

- [库参考中的 `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md)、[ChoiceField](choice-field.md)、[DateButton](date-button.md)、[TimeButton](time-button.md)
- [对话框和控件](../09-dialogs-and-controls.md)
