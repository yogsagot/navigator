<!-- source: 5f9aca1879be -->
# TimeButton

時間列旁邊的 `▐↓▌`，以及它展開的 `TimePicker`：一個小小的時鐘面，時、分、秒並排，每一個的上方和下方各有一個箭頭。按鈕依 `time_format` 讀取它的那一列，開在那個時間（或現在），並以相同的寫法把所選的時間寫回去。[TimeField](time-field.md) 就是把標題、一列和這個按鈕合為一體。

![一個時間列，其時間選擇器已展開，停在 09:30:00](../../en/widgets/shots/time-button.svg)

## 在標記中

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` 指名按鈕讀取並填入的那一列。在那一列中按 Alt+Down 會展開選擇器，與點按按鈕相同。

## 在 Python 中

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` 從程式碼展開選擇器；它傳回 `TimePicker`，或在那一列無法接受時間時傳回 `None`。

## TimePicker

| `TimePicker` 屬性 | 預設值 | 說明 |
|---|---|---|
| `values` | `(0, 0, 0)` | 時、分、秒，一律為 24 小時制。 |
| `column` | `0` | 按鍵遞增或遞減其中哪一個：0、1 或 2。 |
| `seconds` | `True` | 是否顯示並調整秒數。 |
| `twelve` | `False` | 小時是否以 1 到 12 顯示，最後加上一欄 `am`/`pm`。 |

按鈕依它的格式設定 `seconds` 和 `twelve`：`%S` 會顯示秒數，`%p` 會顯示 `am`/`pm` 欄。

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `link` | `None` | 按鈕讀取並填入的那一列。 |
| `time_format` | `"%H:%M:%S"` | 那一列如何寫出時間，以 `strftime` 的指示詞表示。 |

## 按鍵

在那一列中：

| 按鍵 | 作用 |
|---|---|
| Alt+Down | 展開選擇器 |
| Up, Down | 依插入點下的位置遞增或遞減時間 |

在選擇器中：

| 按鍵 | 作用 |
|---|---|
| Left, Right, Tab, Shift+Tab | 選擇時、分或秒 |
| Up, Down | 將所選的那一個加減一，到頭會繞回 |
| PgUp, PgDn | 將它加減十 |
| 兩位數字 | 設定它，並前往下一個 |
| N | 現在 |
| A, P | 上午或下午，在 12 小時制的鐘面上 |
| Enter | 選擇：時間會寫入那一列 |
| Esc | 關閉，那一列保持原樣 |

點按某個數字會選擇它，點按 `▲` 或 `▼` 會調整它，在數字上滾動滾輪則會調整那一個。

## 另請參閱

- [程式庫參考中的 `TimeButton`](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md)、[DateButton](date-button.md)、[MaskedLine](masked-line.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
