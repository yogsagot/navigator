<!-- source: 2693d2f09389 -->
# Timer

一個看不見的控制項，每隔 `interval` 毫秒引發一次 `TimerEvent`，交給它所在的控制項以 `on_timer` 處理。它不繪製任何東西，也不佔空間：把它放進控制項樹中，它在掛載期間就會持續計時。

![一個對話方塊，說明它將在 10 秒後關閉，其文字由計時器持續更新](../../en/widgets/shots/timer.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

計時器改變一個屬性，繫結到該屬性的文字就跟著改變。標記中的 `on_timer:` 行是每次計時觸發時執行的陳述式；若要改為指名一個方法，就給計時器一個 `id`，並在手寫的那一半中撰寫 `on_<id>_timer`。

## 在 Python 中

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` 像任何發出的事件一樣，從計時器向外傳遞，所以最近一個具有 `on_timer` 的控制項會收到它；傳回 `True` 表示已處理。每次觸發都經由事件佇列送達，所以處理常式像按鍵的處理常式一樣在批次中執行，它所改變的內容會在下一個畫格中繪製。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `interval` | `1000` | 兩次事件之間的毫秒數。`0` 或更小會停止它；變更後會重新開始計數。 |

| 事件 | 處理常式 | 攜帶的資料 |
|---|---|---|
| `TimerEvent` | `on_timer` | 無。 |

它只在掛載期間計數：從它加入一棵運作中的控制項樹時開始，若控制項樹在應用程式啟動前就已掛載，則從應用程式啟動時開始，直到它被移除為止。把它放回去會重新開始計數。它的時鐘是應用程式的 `call_every`；不需要控制項的重複動作請直接使用那個。

## 另請參閱

- [程式庫參考中的 `Timer`](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md)，以同一個時鐘轉動
- [事件、命令與按鍵](../05-events-commands-keys.md)，說明發出的事件如何傳遞
