<!-- source: 6d035ea79436 -->
# RadioButtons

一欄選項，其中恰好選取一個：Turbo Vision 的 `TRadioButtons`。它的 `value` 是被選取項目的索引。它是一個 [Cluster](cluster.md)，[CheckBoxes](check-boxes.md) 也是。

![對話方塊中的三個選項按鈕，第二個被選取](../../en/widgets/shots/radio-buttons.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## 在 Python 中

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

以索引或其標題讀取答案：

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `items` | `[]` | 各個標題，每個可帶一個 `~A~` 字母。 |
| `value` | `0` | 被選取項目的索引。 |
| `sel` | `0` | 鍵盤所在的項目；在這裡移動它也會選取該項目。 |
| `enable_mask` | `-1` | 可以選取的項目，每個項目一個位元；清除的位元會讓該項目以灰色顯示。 |
| `tooltips` | `[]` | 每個項目的工具提示，與 `items` 一一對應。 |
| `choice` | | 被選取的標題，不含 `~` 標記（唯讀）。 |

超過 `height` 能容納的列會延續到另一欄。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Up、Down、Home、End | 移動，並選取移到的項目 |
| Left、Right | 有多欄時，移到下一欄 |
| Space | 選取該項目 |
| Alt+字母、字母 | 選取標題中標示該字母的項目 |

點按會選取指標下的項目。

## 另請參閱

- [程式庫參考中的 `RadioButtons`](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md)、[ChoiceField](choice-field.md)、[Cluster](cluster.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
