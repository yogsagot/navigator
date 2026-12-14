<!-- source: c5561b764015 -->
# HorizontalLayout

子項並排，由左到右，每個都和版面配置一樣高。版面配置會算出每個子項的寬度，因此它的子項不接受 `x`、`width` 或 `anchors`：每個子項以樣式提示 `basis` 和 `grow` 要求空間。版面配置本身不繪製任何東西。

![一列搜尋：一個標籤、一個佔用其餘空間的輸入列，以及一個按鈕](../../en/widgets/shots/horizontal-layout.svg)

## 在標記中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

把對話方塊拉寬，只有輸入列會變寬。沒有指定任何提示的子項具有 `grow: 1`，與它的兄弟子項平分剩餘空間。樣式表規則可以一次為整個類別指定：`Dialog Button { basis: 10; grow: 0 }`。

每個子項都和版面配置一樣高。這一列只有一列高，所以按鈕是 `flat`，因為按鈕的陰影需要第二列。

## 在 Python 中

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

對於已經建立的控制項，`merge_style({"basis": 10, "grow": 0})` 會把這些提示加到它已有的樣式上。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `spacing` | `0` | 兩個可見子項之間的空格數。 |
| `justify` | `"start"` | `start`、`center` 或 `end`：當沒有子項會增長、且它們填不滿這一列時，子項的位置。 |

每個子項帶有兩個樣式提示，由版面配置讀取：

| 提示 | 預設值 | 說明 |
|---|---|---|
| `basis` | `0` | 子項要求的格數，依序最先分配。 |
| `grow` | `1` | 所有 basis 分配完之後，它在剩餘空間中的權重；`0` 讓它保持在 basis。 |

隱藏的子項不會得到空間，也沒有間距。重新設定子項的樣式或隱藏子項，會重新排列其餘子項。

## 另請參閱

- [程式庫參考中的 `HorizontalLayout`](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md)、[GridLayout](grid-layout.md)、[DockLayout](dock-layout.md)、[Field](field.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md#版面配置)
