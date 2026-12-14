<!-- source: 4c2eabd8dc21 -->
# Toast

一条一闪而过的消息：一个带边框的小框，告诉用户发生了某件事（例如后台复制已完成），几秒钟后或单击时自行消失。它从不获取键盘，也不等待任何回答；需要回答时请用 [Dialog](dialog.md)。

![屏幕右下角一个标题为 Copy、内容为 12 files copied 的提示消息](../../en/widgets/shots/toast.svg)

## 在标记中

提示消息是在某件事发生时创建的，所以通常从处理函数中弹出，而不是声明出来。不过窗口仍然可以给它一个固定的位置：

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` 让声明出来的提示消息一直保留。自行消失的提示消息会被从控件树中移除，标记下次就没有东西可显示了。

## 在 Python 中

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

把它添加到它所覆盖的控件上，通常是根控件：`app.root.add(toast)`。它的高度和宽度是绑定的，而不是赋值的，否则根控件的布局会让它和屏幕一样大；把 `x` 和 `y` 也绑定，才能在调整大小后让它保持在角落里。它从挂载时开始计算 `seconds`，时间一过或被单击就移除自己；给 `gone` 一个可调用对象就能得知这一点，以便收拢一摞提示消息：

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` 立即移走一条提示消息。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `text` | `""` | 它显示的内容，在一行中。 |
| `title` | `""` | 显示在顶边上，和窗口标题一样。 |
| `seconds` | `5.0` (`TOAST_SECONDS`) | 它显示多久；`0.0` 或更小表示一直显示到被单击。必须是浮点数：`seconds=0` 会被拒绝。 |
| `natural_width` | 计算值 | 它希望的宽度：文本两侧各加一个空格和边框，或标题所需的空间。 |
| `gone` | `None` | 提示消息消失后，以它为参数调用。 |

它的高度为 3 行。在它上面单击左键会关闭它。它的颜色来自样式表中的 `Toast` 规则，在 Navigator 的主题中与工具提示相同。

## 另请参阅

- [库参考中的 `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)，另一种自行出现和消失的框
- [Dialog](dialog.md)，用于需要等待回答的消息
