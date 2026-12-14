<!-- source: 1cf80c3f3072 -->
# Dialog

一個有外框、置中、強制回應的方塊，附有一列按鈕並會傳回一個回答：即 Turbo Vision 的 `TDialog`。這個控制項展示中的其他控制項通常都放在對話方塊裡。對話方塊就是帶有按鈕的 [Modal](modal.md)。

![詢問是否要刪除某個檔案的對話方塊，附有 Yes 與 No 按鈕](../../en/widgets/shots/dialog.svg)

## 在標記中

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## 在 Python 中

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## 執行它並讀取回答

`execute(app)` 會顯示對話方塊，並在它關閉時傳回回答。處理常式絕不 await 它：而是啟動一個去 await 它的任務，否則畫格迴圈會發生死結。

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

它傳回什麼取決於按鈕列；*確定* 傳回 `accept()` 所傳回的值：

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `title` | `""` | 上邊框上的標題。 |
| `buttons` | `"ok-cancel"` | 按鈕列：`ok`、`ok-cancel`、`ok-cancel-help`、`yes-no`、`yes-no-cancel` 或 `none`。 |
| `prompt` | `""` | 按鈕上方的一行文字。 |
| `modal_width`, `modal_height` | `50`, `10` | 它要求的大小；它會置中。 |
| `first_focus` | `None` | 鍵盤最先前往的控制項。 |
| `help_topic` | `""` | 鍵盤在對話方塊內時，F1 顯示的內容。 |
| `closable` | `True` | 是否繪製 `[■]` 角落，以及按它是否會關閉對話方塊。 |
| `close_on_outside_click` | `False` | 在對話方塊外點按是否會像 Esc 一樣取消它。 |
| `buttons_row` | 它自己的 | 對話方塊自己的按鈕，在 Tab 順序中排在最後；用 `buttons: "none"` 時改列出您自己的按鈕。 |

| 回答 | 按鈕列 |
|---|---|
| `accept()` / `None` | 確定 / 取消或 Esc |
| `True` / `False` / `None` | 是 / 否 / 取消或 Esc |

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Tab, Shift+Tab | 下一個或上一個控制項；對話方塊的按鈕排在最後 |
| Alt+字母 | 前往標題中以 `~` 標出該字母的控制項 |
| Enter | 預設按鈕（確定、是） |
| Esc | 取消：對話方塊傳回 `None` |

## 另請參閱

- [程式庫參考中的 `Dialog`](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
