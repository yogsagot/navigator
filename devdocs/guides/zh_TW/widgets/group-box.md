<!-- source: 9e5d10a7bc22 -->
# GroupBox

圍住一組相關控制項、帶標題的單線框，就像 DOS Navigator 的 *系統資訊* 畫它的方塊那樣：Turbo Vision 頂端一列帶有標籤的有框檢視。它從不取得鍵盤；取得鍵盤的是框內的控制項。

![標題為 Options 的群組方塊，圍住兩個核取方塊](../../en/widgets/shots/group-box.svg)

## 在標記中

子項放在方塊自己的座標中；框線佔用每一側最外面的一列和一欄，因此第一個空格是 `x: 1`、`y: 1`。

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## 在 Python 中

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `title` | `""` | 上邊緣的標題，從邊緣往內兩格，兩側各留一個空白；`~A~` 段以快捷鍵顏色繪製。為空：沒有標題。 |

| 樣式屬性 | 預設值 | 說明 |
|---|---|---|
| `border` | `single` | 框線的字元：方塊字元集之一（`single`、`double`……）。 |

它的部件是 `title` 和 `shortcut`，供樣式表為標題及其標示的字母上色。

## 另請參閱

- [程式庫參考中的 `GroupBox`](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md)、[CheckBoxes](check-boxes.md)、[RadioButtons](radio-buttons.md)
- [樣式表](../06-stylesheets.md)
