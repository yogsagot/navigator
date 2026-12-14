<!-- source: a743ccc0260b -->
# Modal

固定、置中、有框線的方塊，在它關閉之前攔下所有輸入：每個 [Dialog](dialog.md) 都有的框線、標題和關閉圖示，但沒有按鈕和答覆。用它來做顯示某些內容、再由程式碼取下的方塊，例如「請稍候」；凡是要詢問的，都用 `Dialog`。

![一個強制回應方塊，說明它正在讀取一個目錄](../../en/widgets/shots/modal.svg)

## 在標記中

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

大小繫結到 `modal_width` 和 `modal_height`，方塊會置中：請設定這兩者，而絕不要設定 `width` 和 `height`，否則方塊顯示時會被拉伸到整個螢幕。

## 在 Python 中

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

強制回應方塊沒有 `execute()`：用應用程式的 `overlay()` 顯示它，用 `close()` 取下它。它顯示期間，它外面的按鍵和點按都不會送到任何地方，而它關閉時，焦點會回到原本的位置。

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `title` | `""` | 置中顯示在上緣，兩側各留一個空格。 |
| `modal_width`, `modal_height` | `50`, `10` | 它要求的大小；它會置中。 |
| `closable` | `True` | 是否繪製 `[■]` 角落圖示，並在點按時關閉方塊。 |
| `first_focus` | `None` | 鍵盤最先到達的控制項，或 Tab 順序中的第一個。 |
| `help_topic` | `""` | 鍵盤在此方塊中時 F1 所顯示的內容。 |

樣式屬性：`border`（預設為 `double`）以及部件 `::title` 和 `::icon`。強制回應方塊會投下陰影。

## 按鍵

| 按鍵 | 作用 |
|---|---|
| Alt+字母 | 啟用標題中以 `~` 標記該字母的控制項 |

Tab 和 Esc 屬於 [Dialog](dialog.md)；單純的強制回應方塊把它們留給自己的控制項。

## 另請參閱

- [程式庫參考中的 `Modal`](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md)、[Window](window.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
