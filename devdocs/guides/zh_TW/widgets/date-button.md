<!-- source: 2d50aa797923 -->
# DateButton

日期列旁邊的 `▐↓▌`，以及它展開的 `Calendar`：帶有可用來選擇的游標的 Turbo Vision `TCalendarView`。按鈕依 `date_format` 讀取它的那一列，開在那一天（或今天），並以相同的寫法把所選的日期寫回去。[DateField](date-field.md) 就是把標題、一列和這個按鈕合為一體。

![一個日期列，其日曆已展開，顯示 2026 年 3 月](../../en/widgets/shots/date-button.svg)

## 在標記中

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` 指名按鈕讀取並填入的那一列。在那一列中按 Alt+Down 會展開日曆，與點按按鈕相同。

## 在 Python 中

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` 從程式碼展開日曆；它傳回 `Calendar`，或在那一列無法接受日期時傳回 `None`。

## Calendar

日曆顯示一個月：最上面一列是兩個箭頭之間的月份和年份，接著是星期名稱、六週，週的下方是以 `date_format` 寫出的游標所在日期，也就是選擇後會寫入的內容。每週從星期一開始（`first_weekday`，或對所有日曆設定 `CalendarView.default_first_weekday`）。點按月份或年份會展開它們的清單。`CalendarView` 是沒有框線的同一個方格，供自成一個視窗時使用。

| `CalendarView` 屬性 | 預設值 | 說明 |
|---|---|---|
| `day` | `2000-01-01` | 游標所在的日期；顯示的月份就是它所在的月份。 |
| `first_weekday` | `0` | 第一欄的星期：0 是星期一，6 是星期日。 |
| `date_format` | `""` | 週下方那一列如何寫出日期；空白則沒有那一列。 |
| `system` | `"gregorian"` | 方格所用的曆法，是 `navml.calendars.SYSTEMS` 的一個鍵。 |
| `label` | `""` | 週下方那一列寫出日期所用的曆法。 |
| `compact` | `False` | 只顯示該月實際有的週，寫出日期的那一列緊接在下方。 |

## 屬性

| 屬性 | 預設值 | 說明 |
|---|---|---|
| `link` | `None` | 按鈕讀取並填入的那一列。 |
| `date_format` | `"%d-%m-%Y"` | 那一列如何寫出日期，以 `strftime` 的指示詞表示。 |

## 按鍵

在那一列中：

| 按鍵 | 作用 |
|---|---|
| Alt+Down | 展開日曆 |
| Up, Down | 依插入點下的位置遞增或遞減日期 |

在日曆中：

| 按鍵 | 作用 |
|---|---|
| Left, Right, Up, Down | 一天、一週 |
| PgUp, PgDn | 一個月 |
| Ctrl+PgUp, Ctrl+PgDn | 一年 |
| Home, End | 該月的第一天和最後一天 |
| T | 今天 |
| M, Y | 展開月份或年份的清單 |
| Tab, Shift+Tab | 在日期、月份和年份之間切換 |
| Enter, Space | 選擇該日期：它會寫入那一列 |
| Esc | 關閉，那一列保持原樣 |

點按某一天會選擇它；點按箭頭或滾動滾輪會切換月份。

## 另請參閱

- [程式庫參考中的 `DateButton`](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md)、[TimeButton](time-button.md)、[MaskedLine](masked-line.md)、[HistoryList](history-list.md)
- [對話方塊與控制項](../09-dialogs-and-controls.md)
