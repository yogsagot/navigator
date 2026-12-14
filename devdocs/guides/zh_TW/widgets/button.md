<!-- source: c05477d6bb32 -->
# Button

一個可以按下的方塊，標題置中，帶有半格陰影：DOS Navigator 所繪製的 Turbo Vision `TButton`。`►` 和 `◄` 標出 Enter 會按下的那個按鈕。按下時，它會要求執行它的 `command`，或發出一個點按事件。

![一個對話方塊，欄位旁有 Browse 按鈕，下方是 OK 和 Cancel](../../en/widgets/shots/button.svg)

## 在標記中

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

按鈕高兩列（按鈕面和它的陰影），寬度比按鈕面多一欄。`on_click:` 是單行處理常式；沒有這一行時，對帶有 `id` 的子控制項的點按會以 `on_<id>_click` 的形式送到 Python 那一半：

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## 在 Python 中

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

要執行命令而不發出點按事件的按鈕，以 `command=` 接收該命令：一個命令類別或實例，像按鍵或選單項目那樣要求執行。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `text` | `""` | 標題，其中一段 `~A~` 標出按下它的字母。 |
| `default` | `False` | Enter 是否在對話方塊中的任何位置都按下這個按鈕。每個對話方塊一個。 |
| `command` | `None` | 按下時要求執行的命令類別或實例；`None` 則改為發出點按事件。 |
| `flat` | `False` | 繪製時不帶陰影，按鈕面填滿整個矩形：放在一列旁邊的單列小按鈕。 |
| `down` | `False` | 是否繪製成按下狀態：被滑鼠或 Space 按住時。 |

## 事件與按鍵

| 事件 | 時機 |
|---|---|
| `ClickEvent` (`on_click`) | 被 Enter、Space、它的 Alt+字母或點按所按下，且它沒有 `command` |

| 按鍵 | 作用 |
|---|---|
| Enter, Space | 按下它；Space 在放開時才點按 |
| Alt+字母 | 從對話方塊中的任何位置取得鍵盤並按下 |
| Left, Up, Right, Down | 把鍵盤移到同一排中相鄰的按鈕 |

在按鈕上放開滑鼠按鍵時才產生點按。它的工具提示會列出按下它的按鍵。

## 另請參閱

- [程式庫參考中的 `Button`](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md)、[Dialog](dialog.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)、[事件、命令與按鍵](../05-events-commands-keys.md)
