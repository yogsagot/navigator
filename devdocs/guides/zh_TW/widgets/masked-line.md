<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

一行數字位置固定的文字：日期、時間、檔案模式。分隔符號是這一行的一部分，無法被覆寫；只能輸入數字，而且只能輸入在數字的位置上。底下是一個 [InputLine](input-line.md)，因此可放在任何能放輸入列的地方。

![對話方塊中的兩個遮罩列：一個日期和一個八進位檔案模式](../../en/widgets/shots/masked-line.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` 是外形：`9` 是一個數字的位置，`A` 是 12 小時制時間的 `am`/`pm` 中 `a` 或 `p` 的位置，其他任何字元都照原樣繪製並被跳過。`mask_for("%d-%m-%Y")`（在同一個模組中）可從 `strftime` 格式推導出遮罩。

## 在 Python 中

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` 是整段文字，包括分隔符號。空白的一行在輸入數字之前會保持空白；之後，空著的位置是一個空格，因此把 `value` 當作日期讀取之前，請先檢查它。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `mask` | `""` | 外形：`9` 為數字的位置，`A` 為 `am`/`pm` 的位置，其他都是字面字元。 |
| `base` | `10` | 一個位置接受哪些數字，`0` 到 `base - 1`；檔案模式為八。 |
| `page_keys` | `True` | PgUp 和 PgDn 是否以十為單位調整該位置；關閉時，它們會往外傳遞。 |
| `value` | `""` | 文字，與 [InputLine](input-line.md) 的相同。 |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| 數字 | 覆寫插入點下的位置；插入點移到下一個位置 |
| `a`, `p` | 設定 `am`/`pm` 位置，不論插入點在哪裡 |
| Left, Right, Home, End | 在各位置之間移動 |
| Up, Down | 以該位置的位值調整插入點下的數字，會進位和循環 |
| PgUp, PgDn | 以十倍的幅度調整 |
| Delete, Backspace | 清空插入點下的位置；Backspace 隨後往回移一格 |
| Alt+Down | 在 [DateField](date-field.md) 或 [TimeField](time-field.md) 中，展開其按鈕的選擇器 |

除了對話方塊自己的按鍵之外，其他按鍵一律被拒絕，包括字母和貼上。

## 另請參閱

- [程式庫參考中的 `MaskedLine`](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md)、[DateField](date-field.md)、[TimeField](time-field.md)、[InputLine](input-line.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
