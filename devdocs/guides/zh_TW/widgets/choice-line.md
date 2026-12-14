<!-- source: ff1567019586 -->
# ChoiceLine

只能選取、不能輸入的一行：它的文字只能來自一份固定的清單，由旁邊的 `▐↓▌` 按鈕展開。它的外觀和取得焦點的方式都像 [InputLine](input-line.md)，因此不會打錯字。大多數對話方塊透過 [ChoiceField](choice-field.md) 使用它，後者加上了標題和按鈕。

![一個內容為「root」的選擇列，以及它的展開按鈕](../../en/widgets/shots/choice-line.svg)

## 在標記中

清單屬於按鈕：一個給了 `choices`、並連結到這一行的 `History`：

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## 在 Python 中

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` 從程式碼展開清單；`owner.value` 就是所選的值。

## 屬性

`ChoiceLine` 沒有在 [InputLine](input-line.md) 的屬性之外新增任何屬性：`value` 是文字，為按鈕的 `choices` 之一，或是它初始設定的值。清單就是所連結的 `History` 的 `choices`。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| 下列以外的任何按鍵，包括 Enter | 展開清單；可列印的按鍵還會開始在其中搜尋，所以 `ro` 會落在 `root` 上 |
| Tab, Shift+Tab, Esc, Alt+字母 | 交給對話方塊 |
| Up, Down | 交給對話方塊 |

點按也會展開清單；貼上會被拒絕。在展開的清單中，Enter 或按兩下會採用該項目，Esc 則讓這一行保持原樣。

## 另請參閱

- [程式庫參考中的 `ChoiceLine`](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md)、[HistoryList](history-list.md)、[DropDown](drop-down.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
