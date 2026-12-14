<!-- source: ae6b7e0dd26f -->
# ButtonRow

對話方塊自己的一列按鈕：每個按鈕同樣寬、彼此相隔兩格、整列置中。它是一個 [HorizontalLayout](horizontal-layout.md)，負責擺放對話方塊原本得手動擺放的按鈕。

![一個對話方塊，有它自己的一列三個按鈕：Replace、Skip 與 Cancel](../../en/widgets/shots/button-row.svg)

## 在標記中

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

`buttons: "none"` 會拿掉對話方塊自己的 *確定* 與 *取消*；`buttons_row` 則改列出這幾個按鈕，讓它們像對話方塊自己的按鈕一樣在 Tab 順序中排在最後。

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

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `button_width` | `11` | 每個按鈕分得的儲存格數（九格給按鈕面與標記、一格給陰影、一格留空）；`0` 表示依各自的標題決定大小。 |
| `spacing` | `2` | 兩個按鈕之間的儲存格數。 |
| `justify` | `"center"` | 整列的位置；沒有任何按鈕會伸展，所以按鈕保持置中。 |

除非另外指定，按鈕列高兩列。子項在自己 `style:` 中的 `basis`（以及 `grow`）優先於 `button_width`；隱藏的按鈕會讓出它的位置，讓其餘按鈕保持置中。

## 另請參閱

- [程式庫參考中的 `ButtonRow`](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
