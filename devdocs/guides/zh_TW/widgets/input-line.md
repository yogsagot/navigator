<!-- source: c5da391243bf -->
# InputLine

一行可編輯的文字，附有插入點：即 Turbo Vision 的 `TInputLine`。它通常位於對話方塊中，而且常在 [Field](field.md) 裡面，由 Field 加上標題與歷程記錄按鈕。

![對話方塊中的輸入列，內容為「readme.txt」](../../en/widgets/shots/input-line.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` 只設定初始值，絕不繫結：控制項在每次按鍵時都會指派它。請從 Python（`dialog.new_name.value = "readme.txt"`）或以建構函式關鍵字引數給定起始文字。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

在 `accept()` 中或對話方塊傳回回答之後讀回文字：`name.value`。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `value` | `""` | 文字。只設定初始值，絕不繫結。 |
| `max_length` | `0` | 它接受的最長文字；`0` 表示沒有限制。 |
| `password` | `False` | 每個字元都顯示為 `*`，且不複製其中任何內容。 |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Left, Right, Home, End | 移動插入點；Ctrl+Left/Right 以單字為單位；加上 Shift 則選取 |
| Backspace, Delete | 刪除一個字元，或刪除選取範圍 |
| Ctrl+Insert, Ctrl+C | 複製選取範圍 |
| Shift+Insert, Ctrl+V | 貼上 |
| Down | 在輸入列有歷程記錄時，展開歷程記錄 |

按下滑鼠會把插入點放到指標下方，拖曳會選取，按兩下則選取一個單字。

## 另請參閱

- [程式庫參考中的 `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
