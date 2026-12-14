<!-- source: 9c2100ae9b4a -->
# Tooltip

显示控件 `tooltip` 的那个框：鼠标停留在带有工具提示的控件上时，navkit 会在指针旁边显示一个，并在下一次输入时把它移走。Shift+F11 显示键盘所在位置的工具提示，供不报告指针停留的终端以及不用鼠标的人使用。你给出文本；框由应用程序来创建。

![一个对话框，第二个复选框获得焦点，其工具提示显示在它下方](../../en/widgets/shots/tooltip.svg)

## 在标记中

`tooltip` 是每个控件都有的属性，所以无论控件在哪里声明，都只需一行：

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

一个按钮组（cluster）每个项目对应一条工具提示（`tooltips`）；没有自己工具提示的项目显示按钮组自己的 `tooltip`。没有工具提示的控件显示最近一个带有工具提示的祖先控件的内容。

## 在 Python 中

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

图中是在第二个复选框上按下 Shift+F11 的结果：`app.show_focus_tooltip()` 在代码中做同样的事。绘制多样内容的控件按位置作答，重写 `tooltip_at(x, y)`，并用 `tooltip_anchor()` 说明键盘在其中的位置：

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## 工具提示中的按键

普通字符串按原样显示，包括波浪号，因此路径无需转义。要让某个按键以工具提示的 `key` 颜色突出显示，用 `with_keys` 构建文本，它会生成 `Markup`：

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## 属性

| 任何控件上 | 说明 |
|---|---|
| `tooltip` | 鼠标停留在它上面时显示的内容；`""` 表示没有。 |
| `tooltip_passes` | 自己没有工具提示时，是否让祖先控件作答。列表的滚动条上为 `False`。 |
| `tooltip_at(x, y)` | 它自己坐标中某一点的工具提示：除非被重写，否则就是 `tooltip`。 |
| `tooltip_anchor()` | 键盘在它里面的位置，供 Shift+F11 使用：插入符，否则为左上角。 |

| 应用程序上 | 说明 |
|---|---|
| `tooltip_delay` | 指针停留多少毫秒后显示提示框。 |
| `show_focus_tooltip()` | 立即显示键盘所在位置的工具提示；没有时返回 `False`。 |

`Tooltip` 控件本身有 `text`（每行以 `\n` 分隔）和 `anchor`（指针所在的单元格）。它把自己放在锚点右下方一个单元格处，如果会超出边缘则放到左边或上方，并把比屏幕宽的行折行。它的 `::key` 部件为 `Markup` 中指名的按键着色。

## 另请参阅

- [库参考中的 `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)，一种自行消失的框
- [Widget](widget.md)，`tooltip` 在这里声明
