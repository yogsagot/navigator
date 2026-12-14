<!-- source: 579f523063ca -->
# GridLayout

子控制項放在大小相等的格子裡，寬度為固定的欄數，逐列填滿。它本身不繪製任何東西：只負責放置子控制項，所以這裡展示它在對話方塊中容納一組按鈕組成的數字鍵台。

![一個對話方塊，九個按鈕排成三乘三的格線](../../en/widgets/shots/grid-layout.svg)

## 在標記中

子控制項不設 `x`、`y` 或大小：版面配置會給每一個一個格子。版面配置本身則像對話方塊的任何其他子控制項一樣放置。

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## 在 Python 中

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

之後加入的子控制項（`keys.add(...)`）或被隱藏的子控制項（`button.visible = False`）會讓其餘的重新排列：隱藏的子控制項不佔格子。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `columns` | `1` | 每一列有幾個格子。列數由可見的子控制項所需決定。 |
| `spacing` | `0` | 兩欄之間以及兩列之間的空白儲存格數。 |

每一欄一樣寬、每一列一樣高；除不盡而剩下的儲存格分給最後幾欄和幾列。沒有跨欄跨列，也沒有個別欄的大小，子控制項的 `basis` 和 `grow` 提示會被忽略。

## 另請參閱

- [程式庫參考中的 `GridLayout`](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md)、[VerticalLayout](vertical-layout.md)、[DockLayout](dock-layout.md)、[StackLayout](stack-layout.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md#版面配置)
