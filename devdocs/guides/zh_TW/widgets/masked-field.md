<!-- source: 36b89890519f -->
# MaskedField

並排的一個標題與一個 [MaskedLine](masked-line.md)：數字位於固定的位置，其他什麼都不接受。外形與 [Field](field.md) 相同，只是沒有歷程記錄按鈕。

![對話方塊中的遮罩欄位，內容為一個時間](../../en/widgets/shots/masked-field.svg)

## 在標記中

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

`value` 雙向連到內部的輸入列（`field.entry.value`）。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `value` | `""` | 輸入列中的文字（`entry.value` 的別名）。 |
| `label_text` | `""` | 標題，含一段 `~A~`。 |
| `label_width` | `12` | 輸入列開始之前，標題佔用的欄數。 |
| `mask` | `""` | 外形：`9` 是一個數字的位置，其他任何字元都是原樣的文字。 |
| `base` | `10` | 每個位置接受哪些數字，`0` 到 `base - 1`。 |
| `page_keys` | `True` | PgUp 與 PgDn 是以十為單位調整輸入列，還是往外層傳遞。 |
| `key` | `""` | 欄位以名稱表示所編輯的項目，供設定初始值並收集各欄位的頁面使用。 |

它的部分有 id：`caption`（`Label`）與 `entry`（`MaskedLine`）。

## 按鍵

Alt+字母 會把鍵盤移到輸入列；其他按鍵都歸 [MaskedLine](masked-line.md) 處理。

## 另請參閱

- [程式庫參考中的 `MaskedField`](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
