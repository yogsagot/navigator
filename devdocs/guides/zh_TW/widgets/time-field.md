<!-- source: 2238d4e7a151 -->
# TimeField

一個標題、一個存放時間的輸入列，以及一個 `▐↓▌` 按鈕，按下會展開鐘面讓您從中挑選時間：這是一個 [Field](field.md)，其歷程記錄按鈕是一個 [TimeButton](time-button.md)。輸入列是一個 [MaskedLine](masked-line.md)，數字位於 `time_format` 指定的位置。

![對話方塊中一個值為 09:30:00 的時間欄位](../../en/widgets/shots/time-field.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

和 [DateField](date-field.md) 一樣，`TimeField` 沒有自己的高度：要寫 `height: 1`。`value` 是輸入列的文字，以 `time_format` 的寫法表示；在欄位建立之後設定它。

12 小時制格式（`%I:%M %p`）以 `am`/`pm` 讀寫；不含 `%S` 的格式也會讓鐘面省略秒數。

## 在 Python 中

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `label_text` | `""` | 標題，帶一段 `~A~`。 |
| `label_width` | `12` | 輸入列開始之前標題佔用的欄數。 |
| `time_format` | `"%H:%M:%S"` | 輸入列如何寫出時間，使用 `strftime` 的指示詞。 |
| `value` | `""` | 輸入列中的文字（它的 `MaskedLine` 的 `value` 的別名）。 |

它的子控制項有 id：`caption`（[Label](label.md)）、`entry`（[MaskedLine](masked-line.md)）和 `picker`（[TimeButton](time-button.md)）。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| 數字 | 覆寫格式指定給它們的位置 |
| Up、Down | 依插入點下的位置增減時間，跨過一天的邊界時循環 |
| Alt+Down | 展開鐘面 |
| Alt+字母 | 標題中標示的字母讓輸入列取得焦點 |

增減會像時鐘一樣進位：`23:59:30` 加一分鐘是 `00:00:30`。

## 另請參閱

- [程式庫參考中的 `TimeField`](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md)、[DateField](date-field.md)、[MaskedField](masked-field.md)、[Field](field.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
