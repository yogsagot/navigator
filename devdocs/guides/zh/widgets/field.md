<!-- source: 42c4982f6bf9 -->
# Field

一个标题和它所命名的行并排放置，还可以带一个展开以前输入过的行的 `▐↓▌` 按钮：即 [Label](label.md)、[InputLine](input-line.md) 和 [History](history-list.md) 按钮排成一行。大多数对话框用这种方式请求一行文本。

![对话框中的两个字段，第一个带历史按钮](../../en/widgets/shots/field.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

字段高一行；不要写 `height: 1`。输入到 `history_id` 相同的各个字段中的行会由所有这些字段提供；OK 会记录该行，Cancel 则不会。

## 在 Python 中

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` 双向连通内部的输入行（`field.entry.value`）；在 `accept()` 中读取它。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `value` | `""` | 行中的文本（`entry.value` 的别名）。 |
| `label_text` | `""` | 标题，含一个 `~A~` 片段。 |
| `label_width` | `12` | 输入行开始之前标题占用的列数。 |
| `history_id` | `""` | 这一行记入的历史；指定一个就会显示 `▐↓▌` 按钮，它占三列。 |
| `choices` | `[]` | 按钮展开的固定列表，代替历史。 |
| `key` | `""` | 字段按名称编辑的内容，供一个为其字段赋初值并收集它们的页面使用。 |

它的各部分有 id：`caption`（`Label`）、`entry`（`InputLine`）和 `history`（按钮）。

## 按键

| 按键 | 作用 |
|---|---|
| Alt+字母 | 把键盘放到这一行中，该字母即标题所标出的字母 |
| Down | 展开历史或可选项 |

其他所有按键都由 [InputLine](input-line.md) 处理。

## 另请参阅

- [库参考中的 `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md)、[Label](label.md)、[HistoryList](history-list.md)、[MaskedField](masked-field.md)
- [对话框和控件](../09-dialogs-and-controls.md)
