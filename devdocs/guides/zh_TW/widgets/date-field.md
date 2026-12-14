<!-- source: 9a294b3f4fbf -->
# DateField

一個標題、一行存放日期的輸入列，以及會展開日曆供您挑選日期的 `▐↓▌` 按鈕：它是一個 [Field](field.md)，其歷程記錄按鈕換成了 [DateButton](date-button.md)。輸入列是一個 [MaskedLine](masked-line.md)，數字位於 `date_format` 指定的位置。

![對話方塊中的日期欄位，內容為 15-03-2026](../../en/widgets/shots/date-field.svg)

## 在標記中

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

與 [Field](field.md) 不同，`DateField` 沒有自己的高度：請寫上 `height: 1`。`value` 是輸入列的文字，依 `date_format` 的寫法表示。從 Python 設定它的初始值（`dialog.due.value = "15-03-2026"`），並以同樣的方式讀回；`datetime.datetime.strptime(value, format)` 可把它轉成日期。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `label_text` | `""` | 標題，含一段 `~A~`。 |
| `label_width` | `12` | 輸入列開始之前，標題佔用的欄數。 |
| `date_format` | `"%d-%m-%Y"` | 輸入列如何寫出日期，使用 `strftime` 的指示詞。 |
| `value` | `""` | 輸入列中的文字（其 `MaskedLine` 的 `value` 的別名）。 |

它的子項有 id：`caption`（[Label](label.md)）、`entry`（[MaskedLine](masked-line.md)）與 `picker`（[DateButton](date-button.md)）。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| 數字 | 依格式指定的位置覆寫輸入 |
| Up, Down | 依插入點下方的位置調整日期：一天或十天、一個月或十個月、一年到一千年 |
| Alt+Down | 展開日曆 |
| Alt+字母 | 標題中標出的字母會把焦點移到輸入列 |

調整時會像日曆一樣進位：`31-10-2026` 加一天是 `01-11-2026`。

## 另請參閱

- [程式庫參考中的 `DateField`](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
