<!-- source: 712ab3f62a2c -->
# HistoryList

先前輸入過的各行所組成的清單，由輸入列旁的 `▐↓▌` 按鈕展開到輸入列上方：即 Turbo Vision 的 `THistory` 與 `THistoryWindow`。您擺放的是按鈕，也就是 `History`；它開啟的清單則是 `HistoryList`。指定同一個 `history_id` 的所有按鈕共用一個清單，在各次工作階段之間保存在資料庫中。

![一個「Find」對話方塊，它的歷程記錄展開在輸入列上方，游標停在第二個項目](../../en/widgets/shots/history-list.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

按鈕緊接在它的輸入列之後，並以 `link` 指名該輸入列。[Field](field.md) 把標題、輸入列和這個按鈕合而為一：在欄位上寫 `history_id: "find"` 就夠了。

## 在 Python 中

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` 是每個按鈕都使用的儲存區：`add(id, text)` 把一行放到最上面（每個清單保留二十行，最新的在前），`entries(id)` 讀回一個清單，`remove` 與 `clear` 則會遺忘。圖片中的清單是由 `History.open()` 展開的，與在輸入列中按 Down 的效果相同。它先記錄了輸入列本身的 `on_key`，所以清單開啟在第二個項目，也就是前一次輸入的那一行。

要記住輸入的內容，不必再做任何事：接受對話方塊時會記錄每一個有歷程記錄的輸入列，取消則什麼也不記錄。若要自己記錄，請呼叫 `button.record()`。

### 改用固定清單

指定了 `choices` 的按鈕會改為展開這些選項，而不是歷程記錄：由程式交入的清單，例如可以把檔案轉交給哪些使用者。它什麼也不記錄，開啟時停在輸入列目前內容所對應的項目，並可打字搜尋。

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## 屬性

`History`，按鈕：

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `link` | `None` | 它記住並取代其文字的 [InputLine](input-line.md)。 |
| `history_id` | `""` | 哪一個清單；指定同一 id 的每個按鈕都共用它。 |
| `choices` | `[]` | 不是空的時候，改為展開的固定清單，取代歷程記錄。 |

`store` 是它讀取的 `HistoryStore`，除非程式交入別的，否則是 `HISTORY`。它展開的 `HistoryList` 是一個 [ListViewer](list-viewer.md)，左右各比輸入列寬一欄、高八列，並裁切在對話方塊範圍內。

## 事件與按鍵

| 按鍵 | 作用 |
|---|---|
| 在輸入列中按 Down，或點按 `▐↓▌` | 記錄輸入列並展開清單 |
| Enter、按兩下 | 把項目放入輸入列並全部選取，讓打字取代它 |
| Esc | 關閉清單；輸入列保持原狀 |
| Del | 遺忘游標所在的項目（僅限歷程記錄） |
| 打字 | 搜尋 `choices` 清單：第一個以此開頭的項目 |

## 另請參閱

- [程式庫參考中的 `History` 與 `HistoryList`](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [資料庫](../12-database.md)
