<!-- source: 4c2eabd8dc21 -->
# Toast

一句一閃而過的話：一個小小的有框方塊，告訴您發生了某件事，例如背景中的複製已經完成，並在幾秒後或被點按時自行消失。它從不取得鍵盤，也不等待任何答覆；需要答覆時，請使用 [Dialog](dialog.md)。

![標題為 Copy、內容為 12 files copied 的快顯通知，位於畫面右下角](../../en/widgets/shots/toast.svg)

## 在標記中

快顯通知是在某件事發生時才建立的，因此是從處理常式中顯示，而不是宣告出來的。不過視窗仍然可以給它一個自己的位置：

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

`seconds: 0.0` 讓宣告的快顯通知一直保留。會自行消失的快顯通知會從樹狀結構中移除，標記下次就沒有東西可以顯示了。

## 在 Python 中

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

把它加到它要覆蓋顯示的控制項上，通常是根：`app.root.add(toast)`。它的高度和寬度是繫結而不是指派的，否則根的版面配置會讓它和畫面一樣大；也繫結 `x` 和 `y`，即可在調整大小時讓它留在角落。它從掛載時開始計算 `seconds`，時間到或被點按時就移除自己；給 `gone` 一個可呼叫物件即可得知此事，例如用來收攏一疊快顯通知：

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

`dismiss()` 會立即移除一個快顯通知。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `text` | `""` | 它所說的內容，只有一行。 |
| `title` | `""` | 在上邊緣，如同視窗的標題。 |
| `seconds` | `5.0`（`TOAST_SECONDS`） | 保持顯示多久；`0.0` 或更小表示直到被點按為止。為浮點數：`seconds=0` 會被拒絕。 |
| `natural_width` | 計算值 | 它希望的寬度：文字兩側各加一個空格和框線，或標題所需的空間。 |
| `gone` | `None` | 快顯通知消失後，以它為引數呼叫。 |

它的高度是 3 列。以滑鼠左鍵點按它會關閉它。它的顏色是樣式表中 `Toast` 規則的顏色，在 Navigator 的主題中則是工具提示的顏色。

## 另請參閱

- [程式庫參考中的 `Toast`](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md)，另一種會自行出現和消失的方塊
- [Dialog](dialog.md)，用於等待答覆的訊息
