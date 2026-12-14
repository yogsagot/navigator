<!-- source: b45439e2b546 -->
# Spinner

工作進行時不斷轉動的一個儲存格：用於無法預知何時結束的工作，讓顯示 *Reading file* 的方塊看起來不像程式當掉了。只要它在螢幕上，它就會每隔 `interval` 毫秒自行前進一格。

![一個正在讀取檔案的方塊，訊息旁有一個轉動中的旋轉指示器](../../en/widgets/shots/spinner.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## 在 Python 中

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

它在掛載時開始轉動，在移除時停止：不需要手動啟動或停止。把 `interval` 設為 `0` 讓它靜止，或在工作完成後隱藏它（`visible`）。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `interval` | `100` | 畫格之間的毫秒數；`0` 或更小會讓它靜止。 |
| `frame` | `0` | 目前顯示的畫格；它會一直往上數，儲存格顯示它對字元組長度取餘數的結果。 |

| 樣式屬性 | 預設值 | 說明 |
|---|---|---|
| `frames` | `auto` | 它輪流顯示的字元：`auto` 和 `dos`（`▌▀▐▄`）、`braille`（`⠋⠙⠹…`）或 `ascii`。 |

它自己的值在建構之後指派（`spinner.interval = 0`），而不是以關鍵字引數傳入。

## 另請參閱

- [程式庫參考中的 `Spinner`](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md)，用於長度已知的工作
- [Timer](timer.md)，它以同一個時鐘執行
