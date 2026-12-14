<!-- source: ea6e78e6edaf -->
# DropDown

按鈕在對話方塊的某一列下方展開的方塊：有框線、帶陰影、以強制回應方式疊在對話方塊之上，並由 Esc、一次選擇或在它之外的一次點按收起。它不是您放置的控制項，而是程式庫三個下拉清單共用的基礎——[HistoryList](history-list.md)（一個清單）、[DateButton](date-button.md) 的 `Calendar`（一個月份）和 [TimeButton](time-button.md) 的 `TimePicker`（一個鐘面）——也是您自己的下拉清單的基礎。

![一個選擇欄位，其使用者清單展開在對話方塊之上](../../en/widgets/shots/drop-down.svg)

## 在標記中

下拉清單從不宣告：宣告的是展開它的按鈕。這裡一個 [ChoiceField](choice-field.md) 的 `▐↓▌` 展開由它的 `choices` 組成的 `HistoryList`：

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## 在 Python 中

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` 從程式碼展開它，與在該列上按鍵或點按的效果相同。

## 您自己的下拉清單

把 `DropDown` 混入在它所屬的檢視類別之後，以 `pin_rect` 用螢幕座標放置它，再交給應用程式的 `overlay`。`close()` 收起它：

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `close_on_outside_click` | `True` | 在它之外點按是否會像 Esc 一樣關閉它。 |
| `shadow` | `True` | 投下視窗的陰影（類別屬性）。 |

它從一開始就是強制回應的：鍵盤一直留在它裡面，直到它關閉。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Esc | 關閉它，不做選擇 |
| Enter、按兩下 | 選擇（檢視自己的 `choose()`） |

檢視自己的按鍵優先：`HistoryList` 以方向鍵移動，並隨輸入搜尋。

## 另請參閱

- [程式庫參考中的 `DropDown`](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md)、[ChoiceField](choice-field.md)、[DateButton](date-button.md)、[TimeButton](time-button.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
