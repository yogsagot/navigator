<!-- source: 9c2100ae9b4a -->
# Tooltip

顯示控制項 `tooltip` 的方塊：當滑鼠停在一個有工具提示的控制項上時，navkit 會在指標旁顯示它，並在下一次輸入時移除。Shift+F11 會顯示鍵盤所在位置的工具提示，供不回報指標停留的終端機，以及不想伸手拿滑鼠的人使用。文字由您提供；方塊由應用程式建立。

![一個對話方塊，第二個核取方塊取得焦點，下方顯示它的工具提示](../../en/widgets/shots/tooltip.svg)

## 在標記中

`tooltip` 是每個控制項都有的屬性，因此在宣告控制項的任何地方都只要一行：

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

叢集為每個項目接受一個工具提示（`tooltips`）；沒有工具提示的項目會顯示叢集自己的 `tooltip`。沒有工具提示的控制項會顯示最近一個有工具提示的祖先所說的內容。

## 在 Python 中

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

圖片是在第二個核取方塊上按下 Shift+F11 的結果：`app.show_focus_tooltip()` 從程式碼做同樣的事。繪製多樣東西的控制項會依位置回答，覆寫 `tooltip_at(x, y)`，並以 `tooltip_anchor()` 說明鍵盤位於其中的哪裡：

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## 工具提示中的按鍵

一般字串會照原樣顯示，連波浪號也一樣，因此路徑永遠不需要跳脫。若要以工具提示的 `key` 顏色突顯按鍵，請用 `with_keys` 建立文字，它會產生 `Markup`：

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## 屬性

| 在任何控制項上 | 說明 |
|---|---|
| `tooltip` | 滑鼠停在它上面時顯示的內容；`""` 表示沒有。 |
| `tooltip_passes` | 它自己沒有工具提示時，是否讓祖先來回答。清單的捲軸上為 `False`。 |
| `tooltip_at(x, y)` | 它自己座標中某一點的工具提示：除非被覆寫，否則就是 `tooltip`。 |
| `tooltip_anchor()` | 鍵盤在它之中的位置，供 Shift+F11 使用：插入點，否則是角落。 |

| 在應用程式上 | 說明 |
|---|---|
| `tooltip_delay` | 指標停留多少毫秒後顯示方塊。 |
| `show_focus_tooltip()` | 立即顯示鍵盤所在位置的工具提示；沒有時為 `False`。 |

`Tooltip` 控制項本身有 `text`（每行以 `\n` 分隔）和 `anchor`（指標所在的格子）。它把自己放在錨點右下方一格，若會超出邊緣則改放在左邊或上方，並把比畫面寬的行自動換行。它的 `::key` 部件為 `Markup` 中指名的按鍵上色。

## 另請參閱

- [程式庫參考中的 `Tooltip`](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)，一種會自行消失的方塊
- [Widget](widget.md)，`tooltip` 宣告於此
