<!-- source: 61af99a2ba22 -->
# VerticalLayout

子項上下排列，由上到下，每個都和版面配置一樣寬。版面配置會算出每個子項的高度，因此它的子項不接受 `y`、`height` 或 `anchors`：每個子項以樣式提示 `basis` 和 `grow` 要求空間。版面配置本身不繪製任何東西。

![一欄帶標籤的輸入列，底部有一列按鈕](../../en/widgets/shots/vertical-layout.svg)

## 在標記中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

除了空的標籤之外，每個子項都有固定的 basis 和 `grow: 0`，而空標籤佔用剩下的空間：把對話方塊拉高，按鈕仍留在底部。在版面配置中再放版面配置，就是用列和欄組成方塊的方法。

## 在 Python 中

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `spacing` | `0` | 兩個可見子項之間的空白列數。 |
| `justify` | `"start"` | `start`、`center` 或 `end`：當沒有子項會增長、且它們填不滿這一欄時，子項的位置。 |

每個子項帶有兩個樣式提示，由版面配置讀取：

| 提示 | 預設值 | 說明 |
|---|---|---|
| `basis` | `0` | 子項要求的列數，依序最先分配。 |
| `grow` | `1` | 所有 basis 分配完之後，它在剩餘空間中的權重；`0` 讓它保持在 basis。 |

隱藏的子項不會得到空間，也沒有間距，因此隱藏一個子項會收攏空隙。沒有剩餘列可用的子項會被限制為零列，而不是擠壓它前面的子項。

## 另請參閱

- [程式庫參考中的 `VerticalLayout`](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md)、[GridLayout](grid-layout.md)、[DockLayout](dock-layout.md)、[StackLayout](stack-layout.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md#版面配置)
