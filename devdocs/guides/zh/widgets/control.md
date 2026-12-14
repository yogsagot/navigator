<!-- source: bb334b16b18d -->
# Control

对话框中一切能接收键盘输入的东西的基础：Turbo Vision 中可获得焦点的视图。`Control` 是一个 [Widget](widget.md)，除非被禁用，否则会获得焦点，响应自己的 `~X~` 字母，并把声明的属性作为构造函数的关键字参数接收。库中没有的控件，可以继承它来编写。

![一个对话框，其中有基于 Control 的数量步进器和一个 OK 按钮](../../en/widgets/shots/control.svg)

## 在标记中

控件的标记一半声明它持有什么；如何绘制、按键做什么，归手写的一半（`stepper.nml` 旁边的 `stepper.py`）：

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

放进对话框后，它和其他控件一样：`Stepper:` 加上 `text: "~Q~uantity"`、`value: 3`，对话框的 Tab 顺序、它的字母和 `disabled` 立即生效。

## 在 Python 中

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` 让 `Stepper(value=3)` 可以工作：类声明的每个响应式值都是一个关键字参数。对话框的第一个控件获得键盘，所以图中的步进器处于焦点状态。

样式表按类名、部件和状态为它设置样式（主题自己的变量让它保持对话框的外观）：

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## 它在 Widget 之上增加了什么

| 名称 | 说明 |
|---|---|
| `accepts_focus` | 类属性：启用时它是否会获得键盘。[Label](label.md) 为 `False`。 |
| `disabled` | 把它移出 Tab 顺序并显示为灰色；当它或某个祖先被禁用时，`inert` 为真。 |
| `can_focus` | 绑定到 `accepts_focus and not inert`：只读取，不要赋值。 |
| `key` | 它所编辑内容的名称，供按此名称填充和收集控件的页面使用。 |
| `shortcut` | 计算值：其 `text` 中的 `~letter~`，小写，或 `""`。 |
| `shortcut_match(letter)` | 该字母现在是否能到达它。 |
| `activate(letter)` | 该字母做什么：获得焦点，除非子类另有规定（按钮会被按下）。 |
| `on_mouse_click` | 左键按下时获得焦点，并且不认领事件：在重写中先调用它。 |

`parse_shortcut("~O~K")` 返回 `("OK", 0, "o")`；`shortcut_runs` 和 `draw_caption` 在一次调用中绘制带有高亮字母的标题。

## 另请参阅

- [库参考中的 `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)，复选框和单选按钮背后的控件
- [Widget](widget.md)，以及[对话框和控件](../09-dialogs-and-controls.md)
