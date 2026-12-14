<!-- source: 36b89890519f -->
# MaskedField

一个标题和一个 [MaskedLine](masked-line.md) 并排放置：数字位于固定位置，别的都不接受。具有 [Field](field.md) 的形状，但没有历史按钮。

![对话框中一个存有时间的掩码字段](../../en/widgets/shots/masked-field.svg)

## 在标记中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## 在 Python 中

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` 双向连通内部的输入行（`field.entry.value`）。

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `value` | `""` | 行中的文本（`entry.value` 的别名）。 |
| `label_text` | `""` | 标题，含一个 `~A~` 片段。 |
| `label_width` | `12` | 输入行开始之前标题占用的列数。 |
| `mask` | `""` | 形状：`9` 表示一个数字的位置，其他任何字符都是字面字符。 |
| `base` | `10` | 一个位置接受哪些数字，`0` 到 `base - 1`。 |
| `page_keys` | `True` | PgUp 和 PgDn 是把该行按十调整，还是向外传递。 |
| `key` | `""` | 字段按名称编辑的内容，供一个为其字段赋初值并收集它们的页面使用。 |

它的各部分有 id：`caption`（`Label`）和 `entry`（`MaskedLine`）。

## 按键

Alt+字母把键盘放到这一行中；其他所有按键都由 [MaskedLine](masked-line.md) 处理。

## 另请参阅

- [库参考中的 `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md)、[Field](field.md)、[DateField](date-field.md)、[TimeField](time-field.md)
- [对话框和控件](../09-dialogs-and-controls.md)
