<!-- source: a743ccc0260b -->
# Modal

一个位置固定、居中、带边框的框，在关闭之前独占所有输入：每个 [Dialog](dialog.md) 都有的边框、标题和关闭图标，但没有按钮和回答。用它做一个只显示内容、由代码关闭的框，例如“请稍候”；凡是要询问的，都用 `Dialog`。

![一个模态框，说明正在读取一个目录](../../en/widgets/shots/modal.svg)

## 在标记中

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

大小绑定到 `modal_width` 和 `modal_height`，框会居中：设置这两个属性，永远不要设置 `width` 和 `height`，否则框显示时会被拉伸到整个屏幕。

## 在 Python 中

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

模态框没有 `execute()`：用应用程序的 `overlay()` 显示它，用 `close()` 关闭它。它显示期间，在它之外的按键和点击不会到达任何地方；它关闭时，焦点回到原来的位置。

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `title` | `""` | 在上边缘居中显示，两侧各留一个空格。 |
| `modal_width`, `modal_height` | `50`, `10` | 它请求的大小；它会居中。 |
| `closable` | `True` | 是否绘制 `[■]` 角，以及点击它是否关闭框。 |
| `first_focus` | `None` | 键盘首先进入的控件，否则为 Tab 顺序中的第一个。 |
| `help_topic` | `""` | 键盘在框内时 F1 显示的内容。 |

样式属性：`border`（默认为 `double`）以及部件 `::title` 和 `::icon`。模态框会投下阴影。

## 按键

| 按键 | 作用 |
|---|---|
| Alt+字母 | 激活标题中用 `~` 标出该字母的控件 |

Tab 和 Esc 属于 [Dialog](dialog.md)；单纯的模态框把它们留给自己的控件。

## 另请参阅

- [库参考中的 `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)、[Window](window.md)
- [对话框和控件](../09-dialogs-and-controls.md)
