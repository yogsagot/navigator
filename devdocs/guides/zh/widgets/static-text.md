<!-- source: ca0c83f4b971 -->
# StaticText

一块会自动换行、从不获取键盘的文本：Turbo Vision 的 `TStaticText`。对话框自己要说的话就放在这里面。属于某个控件、并能让该控件获得焦点的标题则是 [Label](label.md)。

![对话框中的静态文本：一段自动换行的文字和一行居中的文字](../../en/widgets/shots/static-text.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` 除非另行指定，否则只有一行高：自动换行的文本要给它一个 `height`。

## 在 Python 中

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

给 `text` 赋值即可更改它显示的内容；它会重绘。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `text` | `""` | 文本。可以包含换行符和一个 `~A~` 部分，后者用快捷键颜色绘制。 |
| `align` | `"left"` | `left`、`center` 或 `right`，对每一行分别生效。 |
| `wrap` | `False` | 把比控件宽的行折到下一行；关闭时，该行被截断。 |
| `links` | `False` | 把文本中的 `http://` 或 `https://` 地址写成终端可以打开的超链接。 |

## 另请参阅

- [库参考中的 `StaticText`](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md)、[Button](button.md)
- [对话框和控件](../09-dialogs-and-controls.md)
