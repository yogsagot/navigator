<!-- source: 5cc31465d886 -->
# ChoiceField

標題、一個 [ChoiceLine](choice-line.md) 以及展開其選項的 `▐↓▌` 按鈕，排成一列：值只能是固定清單中之一的 [Field](field.md)。純粹以標記寫成，是三者組成的 `HorizontalLayout`。

![對話方塊中的兩個選擇欄位，擁有者 "root" 與群組 "staff"](../../en/widgets/shots/choice-field.svg)

## 在標記中

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` 和 `choices` 是那一列與那個按鈕的屬性的別名，所以呼叫端永遠不必深入內部：`dialog.owner.value`。別名要等欄位建立好它的子控制項之後才會連到目標，所以請在建構之後設定它們，而不要當成建構函式關鍵字引數。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `label_text` | `""` | 標題，其中一個 `~A~` 字母會讓那一列取得焦點。 |
| `label_width` | `12` | 標題在那一列之前所佔的欄數。 |
| `value` | `""` | 那一列中的文字：`choices` 之一，或是它被預先填入的值。 |
| `choices` | `[]` | 按鈕展開的內容。 |
| `key` | `""` | 它所編輯的項目名稱，供預先填入並收集欄位的頁面使用。 |

它高一列；不要在它下面寫 `height: 1`。子控制項是 `caption`、`entry` 和 `history`。

## 按鍵

與 [ChoiceLine](choice-line.md) 的相同：除了 Tab、Shift+Tab、Esc、Up、Down 和 Alt+字母之外，每個按鍵都會展開清單，可列印的按鍵則在其中搜尋。Alt 加標題的字母會把鍵盤放到那一列。

## 另請參閱

- [程式庫參考中的 `ChoiceField`](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md)、[Field](field.md)、[DropDown](drop-down.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
