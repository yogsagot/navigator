<!-- source: c05477d6bb32 -->
# Button

一个可按下的框，标题居中，带半块字符的阴影：DOS Navigator 所绘制的 Turbo Vision `TButton`。`►` 和 `◄` 标出 Enter 会按下的按钮。按下时，它请求执行自己的 `command`，或者发出一次点击。

![一个对话框：输入框旁有一个 Browse 按钮，下方是 OK 和 Cancel](../../en/widgets/shots/button.svg)

## 在标记中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

按钮高两行（按钮面和它的阴影），比按钮面宽一列。`on_click:` 是一行处理函数；没有这一行时，点击一个带 `id` 的子控件会以 `on_<id>_click` 到达 Python 一半：

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## 在 Python 中

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

运行命令而不是发出点击的按钮用 `command=` 接收命令：一个命令类或实例，像按键或菜单项那样请求执行。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `text` | `""` | 标题，其中一段 `~A~` 标出按下它的字母。 |
| `default` | `False` | 在对话框的任何位置按 Enter 是否都按下此按钮。每个对话框一个。 |
| `command` | `None` | 按下时请求执行的命令类或实例；为 `None` 时改为发出点击。 |
| `flat` | `False` | 不画阴影，按钮面填满整个矩形：放在一行旁边的单行小按钮。 |
| `down` | `False` | 是否画成按下状态：被鼠标或 Space 按住时。 |

## 事件和按键

| 事件 | 时机 |
|---|---|
| `ClickEvent` (`on_click`) | 由 Enter、Space、它的 Alt+字母或点击按下，且没有 `command` 时 |

| 按键 | 作用 |
|---|---|
| Enter, Space | 按下它；Space 在松开时才点击 |
| Alt+字母 | 从对话框的任何位置取得键盘并按下 |
| Left, Up, Right, Down | 把键盘交给同一行中相邻的按钮 |

在按钮上方松开鼠标键时产生点击。它的工具提示列出按下它的按键。

## 另请参阅

- [库参考中的 `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)、[Dialog](dialog.md)
- [对话框和控件](../09-dialogs-and-controls.md)、[事件、命令和按键](../05-events-commands-keys.md)
