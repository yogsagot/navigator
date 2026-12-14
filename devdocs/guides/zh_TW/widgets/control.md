<!-- source: bb334b16b18d -->
# Control

對話方塊中一切能接收鍵盤的東西的基礎：Turbo Vision 的可取得焦點的檢視。`Control` 是一個 [Widget](widget.md)，除非被停用否則會取得焦點，會回應它的 `~X~` 字母，並把它宣告的屬性當作建構函式關鍵字引數接收。程式庫沒有的控制項，就從它衍生子類別。

![一個對話方塊，含有以 Control 建立的數量調整控制項和一個 OK 按鈕](../../en/widgets/shots/control.svg)

## 在標記中

控制項的標記那一半宣告它持有什麼；它如何繪製、按鍵做什麼，則屬於手寫的那一半（`stepper.nml` 旁邊的 `stepper.py`）：

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

放進對話方塊後，它就像任何控制項一樣：`Stepper:` 加上 `text: "~Q~uantity"`、`value: 3`，對話方塊的 Tab 順序、它的字母和 `disabled` 立即生效。

## 在 Python 中

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` 讓 `Stepper(value=3)` 能夠運作：類別宣告的每個反應式值都是一個關鍵字引數。對話方塊的第一個控制項取得鍵盤，所以圖中的調整控制項處於焦點狀態。

樣式表依它的類別名稱、部件和狀態設定樣式（主題自己的變數讓它保持對話方塊的外觀）：

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## 它在 Widget 之上增加了什麼

| 名稱 | 說明 |
|---|---|
| `accepts_focus` | 類別屬性：啟用時它是否會接收鍵盤。[Label](label.md) 為 `False`。 |
| `disabled` | 把它移出 Tab 順序並以灰色顯示；它或某個上層控制項被停用時，`inert` 為真。 |
| `can_focus` | 繫結到 `accepts_focus and not inert`：只讀取，不要指派。 |
| `key` | 它所編輯的項目名稱，供依此名稱設定初值並收集控制項的頁面使用。 |
| `shortcut` | 計算值：它的 `text` 中的 `~letter~`，小寫，或 `""`。 |
| `shortcut_match(letter)` | 該字母目前是否能到達它。 |
| `activate(letter)` | 該字母做什麼：取得焦點，除非子類別另有規定（按鈕會被按下）。 |
| `on_mouse_click` | 按下左鍵時取得焦點，且不宣告處理了事件：覆寫時先呼叫它。 |

`parse_shortcut("~O~K")` 傳回 `("OK", 0, "o")`；`shortcut_runs` 和 `draw_caption` 以一次呼叫繪製標題並醒目提示其字母。

## 另請參閱

- [程式庫參考中的 `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)，核取方塊和選項按鈕背後的控制項
- [Widget](widget.md)，以及[對話方塊與控制項](../09-dialogs-and-controls.md)
