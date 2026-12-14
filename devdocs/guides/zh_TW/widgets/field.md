<!-- source: 42c4982f6bf9 -->
# Field

並排的一個標題與它所指的輸入列，另可附一個 `▐↓▌` 按鈕，展開先前輸入過的各行：一列中的一個 [Label](label.md)、一個 [InputLine](input-line.md) 和一個 [History](history-list.md) 按鈕。大多數對話方塊就是這樣要求輸入一行文字。

![對話方塊中的兩個欄位，第一個附有歷程記錄按鈕](../../en/widgets/shots/field.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

欄位高一列；不要寫 `height: 1`。在同一個 `history_id` 的欄位中輸入過的各行，所有這些欄位都會提供；*確定* 會記錄這一行，*取消* 則不會。

## 在 Python 中

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` 雙向連到內部的輸入列（`field.entry.value`）；請在 `accept()` 中讀取它。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `value` | `""` | 輸入列中的文字（`entry.value` 的別名）。 |
| `label_text` | `""` | 標題，含一段 `~A~`。 |
| `label_width` | `12` | 輸入列開始之前，標題佔用的欄數。 |
| `history_id` | `""` | 輸入列記錄到的歷程記錄；指定之後會顯示 `▐↓▌` 按鈕，佔三欄。 |
| `choices` | `[]` | 按鈕改為展開的固定清單，取代歷程記錄。 |
| `key` | `""` | 欄位以名稱表示所編輯的項目，供設定初始值並收集各欄位的頁面使用。 |

它的部分有 id：`caption`（`Label`）、`entry`（`InputLine`）與 `history`（按鈕）。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Alt+字母 | 把鍵盤移到輸入列，字母是標題中標出的那一個 |
| Down | 展開歷程記錄或選項清單 |

其他按鍵都歸 [InputLine](input-line.md) 處理。

## 另請參閱

- [程式庫參考中的 `Field`](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
