<!-- source: b17231b80132 -->
# Label

属于旁边那个控件的标题：Turbo Vision 的 `TLabel`。它标出的字母，或者点击它，会把键盘交给其 `link` 所指定的控件；该控件持有键盘时，标签会高亮显示。

![对话框中两个输入行旁边的两个标签](../../en/widgets/shots/label.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` 接收同一文档中的一个 `id`。标题和输入行并排的情形很常见，所以有专门的控件：[Field](field.md)。

## 在 Python 中

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `text` | `""` | 标题，其中一段 `~A~` 标出到达它的字母。 |
| `align` | `"left"` | `left`、`center` 或 `right`。 |
| `link` | `None` | 此标题所属的控件；在标记中，是同一文档中的一个 `id`。 |

## 按键

| 按键 | 作用 |
|---|---|
| Alt+字母 | 把键盘交给链接的控件，字母就是 `~` 所标出的那个 |

点击标签效果相同。标签本身从不获取键盘。

## 另请参阅

- [库参考中的 `Label`](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md)、[StaticText](static-text.md)、[InputLine](input-line.md)
- [对话框和控件](../09-dialogs-and-controls.md)
