<!-- source: ab11515117ab -->
# CheckBoxes

一欄各自獨立的開／關方塊：Turbo Vision 的 `TCheckBoxes`。它的 `value` 是一個數字，每個項目一個位元，所以勾選了第一個和最後一個的三個方塊讀作 `0b101`。它和 [RadioButtons](radio-buttons.md) 一樣是一個 [Cluster](cluster.md)。

![對話方塊中的三個核取方塊，第一個和最後一個已勾選，中間一個為混合狀態](../../en/widgets/shots/check-boxes.svg)

## 在標記中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

從 Python 以數字設定初始勾選：`dialog.options.value = 0b101`。

## 在 Python 中

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

依位元或依標題讀回：

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` 把方塊顯示為 `[?]`，既非開也非關：一個對話方塊管理多個彼此不一致的東西時使用。這樣的位元在 `value` 中為關。按下會把它變為開；`tristate` 中的位元之後還能再回到 `[?]`。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 各個標題，每個可帶一個 `~A~` 字母。 |
| `value` | `0` | 已勾選的方塊，第 *i* 個位元對應第 *i* 個項目。 |
| `mixed` | `0` | 顯示為 `[?]` 的方塊。 |
| `tristate` | `0` | 按下可再回到 `[?]` 的方塊。 |
| `sel` | `0` | 鍵盤所在的項目；移動它不會勾選任何東西。 |
| `enable_mask` | `-1` | 可變更的項目，每個一個位元；清除的位元會讓該項目變灰。 |
| `tooltips` | `[]` | 每個項目的工具提示，與 `items` 一一對應。 |
| `checked` | | 已勾選項目的標題，不含 `~` 標記（唯讀）。 |

項目列數超過 `height` 能容納的部分會接續到另一欄。勾選標記依照應用程式的 `--marks`（`[X]`、`[■]`……），或樣式屬性 `look`。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Up, Down, Home, End | 在項目之間移動 |
| Left, Right | 有多欄時，移到下一欄 |
| Space | 勾選或取消勾選該項目 |
| Alt+字母、字母 | 勾選或取消勾選標題標出該字母的項目 |

點按會勾選指標下的項目。

## 另請參閱

- [程式庫參考中的 `CheckBoxes`](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md)、[Cluster](cluster.md)、[GroupBox](group-box.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
