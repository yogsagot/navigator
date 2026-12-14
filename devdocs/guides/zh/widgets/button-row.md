<!-- source: ae6b7e0dd26f -->
# ButtonRow

对话框自己的一排按钮：每个按钮宽度相同，相隔两个单元格，居中排列。它是一个 [HorizontalLayout](horizontal-layout.md)，替对话框摆放原本要手工摆放的按钮。

![一个带有自己一排三个按钮的对话框：Replace、Skip 和 Cancel](../../en/widgets/shots/button-row.svg)

## 在标记中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` 去掉对话框自己的 OK 和 Cancel；`buttons_row` 改为列出这些按钮，这样它们就像对话框自己的按钮一样排在 Tab 顺序的最后。

## 在 Python 中

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## 属性

| 属性 | 默认值 | 说明 |
|---|---|---|
| `button_width` | `11` | 每个按钮占用的单元格数（九个用于按钮面和标记，一个用于阴影，一个留空）；`0` 表示按各自的标题决定宽度。 |
| `spacing` | `2` | 两个按钮之间的单元格数。 |
| `justify` | `"center"` | 这一行的位置；没有任何按钮会伸展，所以按钮保持居中。 |

除非另有指定，这一行高两行。子控件在其 `style:` 中自己的 `basis`（和 `grow`）优先于 `button_width`；隐藏的按钮让出自己的位置，使其余按钮保持居中。

## 另请参阅

- [库参考中的 `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md)、[Dialog](dialog.md)、[HorizontalLayout](horizontal-layout.md)
- [对话框和控件](../09-dialogs-and-controls.md)
