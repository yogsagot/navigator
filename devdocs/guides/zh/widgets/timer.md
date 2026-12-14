<!-- source: 2693d2f09389 -->
# Timer

一个不可见的控件，每隔 `interval` 毫秒发出一个 `TimerEvent`，由它所在的控件以 `on_timer` 处理。它什么也不绘制，也不占空间：把它放进控件树，它在挂载期间就会计时。

![一个对话框，说明它将在 10 秒后关闭，文本由定时器保持更新](../../en/widgets/shots/timer.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

定时器修改一个属性，绑定到它的文本随之变化。标记中的 `on_timer:` 行是每次计时都会运行的一条语句；要改为指定一个方法，就给定时器一个 `id`，并在手写的一半中写 `on_<id>_timer`。

## 在 Python 中

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` 像任何发出的事件一样从定时器向外传递，所以最近的、带有 `on_timer` 的控件会收到它；返回 `True` 表示已处理。每次计时都通过事件队列投递，因此处理函数像按键的处理函数一样在一个批次中运行，它所做的修改会在下一帧绘制出来。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `interval` | `1000` | 两次事件之间的毫秒数。`0` 或更小会停止它；修改它会重新开始计时。 |

| 事件 | 处理函数 | 携带 |
|---|---|---|
| `TimerEvent` | `on_timer` | 无。 |

它只在挂载期间计时：从它加入一个活动的控件树时起，或者对于在应用程序启动前就已挂载的控件树，从应用程序启动时起，直到它被移除为止。重新放回时会重新开始计时。它的时钟是应用程序的 `call_every`；不需要控件的重复任务可以直接使用它。

## 另请参阅

- [库参考中的 `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md)，它在同一个时钟上转动
- [事件、命令和按键](../05-events-commands-keys.md)，了解发出的事件如何传递
